"""
Clinical Guardian - Vitals Service
"""
from typing import List, Optional
from datetime import datetime, timedelta
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.vitals import VitalSign, VitalTrend
from app.rule_engine.engine import rule_engine
import logging

logger = logging.getLogger(__name__)


class VitalsService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.collection = db.vitals

    async def record_vitals(self, vitals: VitalSign) -> dict:
        """Record new vital signs and trigger rule engine evaluation"""
        vitals_dict = vitals.model_dump()
        vitals_dict["recorded_at"] = vitals.recorded_at or datetime.utcnow()

        # Get patient data for context
        patient = await self.db.patients.find_one({"patient_id": vitals.patient_id})
        patient_data = None
        if patient:
            # Get recent labs for sepsis evaluation
            labs = []
            cursor = self.db.lab_results.find(
                {"patient_id": vitals.patient_id}
            ).sort("test_date", -1).limit(10)
            async for lab in cursor:
                lab["_id"] = str(lab["_id"])
                labs.append(lab)
            patient["_id"] = str(patient["_id"])
            patient["lab_results"] = labs
            patient_data = patient

        # Evaluate through rule engine
        evaluation = await rule_engine.evaluate_vitals(vitals, patient_data)

        vitals_dict["status"] = evaluation["status"]
        vitals_dict["abnormal_flags"] = evaluation["abnormal_flags"]

        # Save vitals
        result = await self.collection.insert_one(vitals_dict)
        vitals_dict["_id"] = str(result.inserted_id)

        # Save generated alerts
        for alert in evaluation["alerts"]:
            alert_dict = alert.model_dump()
            alert_dict["created_at"] = datetime.utcnow()
            alert_dict["is_acknowledged"] = False
            await self.db.alerts.insert_one(alert_dict)

        # Save recommendations
        for rec in evaluation["recommendations"]:
            rec_dict = rec.model_dump()
            rec_dict["created_at"] = datetime.utcnow()
            rec_dict["status"] = "pending"
            await self.db.recommendations.insert_one(rec_dict)

        # Add to clinical timeline
        await self.db.clinical_timeline.insert_one({
            "patient_id": vitals.patient_id,
            "timestamp": datetime.utcnow(),
            "event_type": "vital_sign",
            "title": "Vital Signs Recorded",
            "description": f"HR: {vitals.heart_rate}, BP: {vitals.systolic_bp}/{vitals.diastolic_bp}, "
                          f"Temp: {vitals.temperature}, RR: {vitals.respiratory_rate}, SpO2: {vitals.oxygen_saturation}",
            "severity": evaluation["status"],
            "category": "vitals",
            "source": "system"
        })

        # Update patient risk score
        if evaluation["status"] in ["critical", "warning"]:
            risk_adjustment = 10 if evaluation["status"] == "warning" else 30
            await self.db.patients.update_one(
                {"patient_id": vitals.patient_id},
                {"$inc": {"risk_score": risk_adjustment}, "$set": {"updated_at": datetime.utcnow()}}
            )

        logger.info(
            f"📊 Vitals recorded for {vitals.patient_id}: "
            f"status={evaluation['status']}, alerts={len(evaluation['alerts'])}"
        )
        return {**vitals_dict, "evaluation": evaluation}

    async def get_latest_vitals(self, patient_id: str) -> Optional[dict]:
        """Get most recent vital signs"""
        vitals = await self.collection.find_one(
            {"patient_id": patient_id},
            sort=[("recorded_at", -1)]
        )
        if vitals:
            vitals["_id"] = str(vitals["_id"])
        return vitals

    async def get_vitals_history(
        self, patient_id: str,
        hours: int = 24, limit: int = 100
    ) -> List[dict]:
        """Get vital signs history"""
        since = datetime.utcnow() - timedelta(hours=hours)
        cursor = self.collection.find({
            "patient_id": patient_id,
            "recorded_at": {"$gte": since}
        }).sort("recorded_at", -1).limit(limit)

        vitals = []
        async for v in cursor:
            v["_id"] = str(v["_id"])
            vitals.append(v)
        return vitals

    async def get_vital_trends(self, patient_id: str, vital_type: str, hours: int = 24) -> VitalTrend:
        """Get trend data for a specific vital sign"""
        since = datetime.utcnow() - timedelta(hours=hours)
        cursor = self.collection.find({
            "patient_id": patient_id,
            "recorded_at": {"$gte": since},
            vital_type: {"$exists": True, "$ne": None}
        }).sort("recorded_at", 1)

        values = []
        timestamps = []
        async for v in cursor:
            if v.get(vital_type) is not None:
                values.append(v[vital_type])
                timestamps.append(v["recorded_at"])

        if not values:
            return VitalTrend(
                patient_id=patient_id,
                vital_type=vital_type,
                values=[], timestamps=[],
                trend_direction="insufficient_data"
            )

        # Determine trend direction
        trend = "stable"
        if len(values) >= 3:
            recent = values[-3:]
            if all(recent[i] < recent[i+1] for i in range(len(recent)-1)):
                trend = "rising"
            elif all(recent[i] > recent[i+1] for i in range(len(recent)-1)):
                trend = "falling"
            elif max(recent) - min(recent) > (max(values) - min(values)) * 0.5:
                trend = "erratic"

        return VitalTrend(
            patient_id=patient_id,
            vital_type=vital_type,
            values=values,
            timestamps=timestamps,
            trend_direction=trend,
            average=sum(values) / len(values),
            min_value=min(values),
            max_value=max(values)
        )
