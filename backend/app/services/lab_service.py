"""
Clinical Guardian - Lab Results Service
"""
from typing import List, Optional
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.lab_results import LabTest, LAB_REFERENCE_RANGES
from app.rule_engine.engine import rule_engine
import logging

logger = logging.getLogger(__name__)


class LabService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.collection = db.lab_results

    async def add_lab_result(self, lab: LabTest) -> dict:
        """Add a new lab result and trigger evaluation"""
        lab_dict = lab.model_dump()

        # Auto-fill reference ranges if not provided
        ref = LAB_REFERENCE_RANGES.get(lab.test_name, {})
        if lab_dict.get("reference_range_low") is None:
            lab_dict["reference_range_low"] = ref.get("low")
        if lab_dict.get("reference_range_high") is None:
            lab_dict["reference_range_high"] = ref.get("high")

        # Determine if abnormal
        is_abnormal = False
        abnormal_direction = None
        if lab_dict["reference_range_low"] is not None and lab.value < lab_dict["reference_range_low"]:
            is_abnormal = True
            abnormal_direction = "low"
        elif lab_dict["reference_range_high"] is not None and lab.value > lab_dict["reference_range_high"]:
            is_abnormal = True
            abnormal_direction = "high"

        # Set status
        lab_dict["is_abnormal"] = is_abnormal
        lab_dict["abnormal_direction"] = abnormal_direction
        lab_dict["status"] = "abnormal" if is_abnormal else "normal"
        lab_dict["created_at"] = datetime.utcnow()

        # Convert datetime
        if isinstance(lab_dict.get("test_date"), datetime):
            lab_dict["test_date"] = lab_dict["test_date"].isoformat()

        result = await self.collection.insert_one(lab_dict)
        lab_dict["_id"] = str(result.inserted_id)

        # Evaluate through rule engine
        evaluation = await rule_engine.evaluate_lab_results([lab_dict], lab.patient_id)

        # Save alerts
        for alert in evaluation.get("alerts", []):
            alert_dict = alert.model_dump()
            alert_dict["created_at"] = datetime.utcnow()
            alert_dict["is_acknowledged"] = False
            await self.db.alerts.insert_one(alert_dict)

        # Save recommendations
        for rec in evaluation.get("recommendations", []):
            rec_dict = rec.model_dump()
            rec_dict["created_at"] = datetime.utcnow()
            rec_dict["status"] = "pending"
            await self.db.recommendations.insert_one(rec_dict)

        # Add to clinical timeline
        severity = "critical" if evaluation.get("critical_results") else ("warning" if is_abnormal else "normal")
        await self.db.clinical_timeline.insert_one({
            "patient_id": lab.patient_id,
            "timestamp": datetime.utcnow(),
            "event_type": "lab_result",
            "title": f"Lab Result: {lab.test_name}",
            "description": f"{lab.test_name}: {lab.value} {ref.get('unit', '')} "
                          f"(Ref: {lab_dict['reference_range_low']}-{lab_dict['reference_range_high']})",
            "severity": severity,
            "category": "lab",
            "source": lab.ordered_by or "lab"
        })

        logger.info(f"🔬 Lab result added: {lab.test_name}={lab.value} for {lab.patient_id} (abnormal={is_abnormal})")

        return {**lab_dict, "evaluation": evaluation}

    async def get_patient_labs(
        self, patient_id: str, category: Optional[str] = None, limit: int = 50
    ) -> List[dict]:
        """Get lab results for a patient"""
        query = {"patient_id": patient_id}
        if category:
            query["category"] = category

        cursor = self.collection.find(query).sort("test_date", -1).limit(limit)
        labs = []
        async for lab in cursor:
            lab["_id"] = str(lab["_id"])
            labs.append(lab)
        return labs

    async def get_lab_history(self, patient_id: str, test_name: str, limit: int = 20) -> List[dict]:
        """Get historical values for a specific lab test"""
        cursor = self.collection.find({
            "patient_id": patient_id,
            "test_name": test_name
        }).sort("test_date", -1).limit(limit)

        results = []
        async for lab in cursor:
            lab["_id"] = str(lab["_id"])
            results.append(lab)
        return results
