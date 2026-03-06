"""
Clinical Guardian - Alert & Recommendation Service
"""
from typing import List, Optional
from datetime import datetime
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.alert import AlertStats
import logging

logger = logging.getLogger(__name__)


class AlertService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.alerts = db.alerts
        self.recommendations = db.recommendations

    # ---- ALERTS ----

    async def get_patient_alerts(
        self, patient_id: str, acknowledged: Optional[bool] = None,
        severity: Optional[str] = None, limit: int = 50
    ) -> List[dict]:
        """Get alerts for a patient"""
        query = {"patient_id": patient_id}
        if acknowledged is not None:
            query["is_acknowledged"] = acknowledged
        if severity:
            query["severity"] = severity

        cursor = self.alerts.find(query).sort("created_at", -1).limit(limit)
        alerts = []
        async for alert in cursor:
            alert["_id"] = str(alert["_id"])
            alerts.append(alert)
        return alerts

    async def get_all_alerts(
        self, acknowledged: Optional[bool] = None,
        severity: Optional[str] = None, limit: int = 100
    ) -> List[dict]:
        """Get all alerts across patients"""
        query = {}
        if acknowledged is not None:
            query["is_acknowledged"] = acknowledged
        if severity:
            query["severity"] = severity

        cursor = self.alerts.find(query).sort("created_at", -1).limit(limit)
        alerts = []
        async for alert in cursor:
            alert["_id"] = str(alert["_id"])
            alerts.append(alert)
        return alerts

    async def acknowledge_alert(self, alert_id: str, acknowledged_by: str, notes: str = None) -> Optional[dict]:
        """Acknowledge an alert"""
        try:
            result = await self.alerts.find_one_and_update(
                {"_id": ObjectId(alert_id)},
                {"$set": {
                    "is_acknowledged": True,
                    "acknowledged_by": acknowledged_by,
                    "acknowledged_at": datetime.utcnow(),
                    "resolution_notes": notes
                }},
                return_document=True
            )
            if result:
                result["_id"] = str(result["_id"])
            return result
        except Exception as e:
            logger.error(f"Error acknowledging alert {alert_id}: {e}")
            return None

    async def resolve_alert(self, alert_id: str, notes: str = None) -> Optional[dict]:
        """Resolve an alert"""
        try:
            result = await self.alerts.find_one_and_update(
                {"_id": ObjectId(alert_id)},
                {"$set": {
                    "is_resolved": True,
                    "resolved_at": datetime.utcnow(),
                    "resolution_notes": notes
                }},
                return_document=True
            )
            if result:
                result["_id"] = str(result["_id"])
            return result
        except Exception as e:
            logger.error(f"Error resolving alert {alert_id}: {e}")
            return None

    async def get_alert_stats(self, patient_id: Optional[str] = None) -> AlertStats:
        """Get alert statistics"""
        query = {}
        if patient_id:
            query["patient_id"] = patient_id

        total = await self.alerts.count_documents(query)

        severity_counts = {}
        for sev in ["info", "warning", "critical", "emergency"]:
            q = {**query, "severity": sev}
            severity_counts[sev] = await self.alerts.count_documents(q)

        unack = await self.alerts.count_documents({**query, "is_acknowledged": False})

        # Count by category
        by_category = {}
        pipeline = [
            {"$match": query},
            {"$group": {"_id": "$category", "count": {"$sum": 1}}}
        ]
        async for doc in self.alerts.aggregate(pipeline):
            by_category[doc["_id"]] = doc["count"]

        return AlertStats(
            total_alerts=total,
            critical_count=severity_counts.get("critical", 0),
            warning_count=severity_counts.get("warning", 0),
            emergency_count=severity_counts.get("emergency", 0),
            info_count=severity_counts.get("info", 0),
            unacknowledged=unack,
            by_category=by_category
        )

    # ---- RECOMMENDATIONS ----

    async def get_patient_recommendations(
        self, patient_id: str, status: Optional[str] = None, limit: int = 50
    ) -> List[dict]:
        """Get recommendations for a patient"""
        query = {"patient_id": patient_id}
        if status:
            query["status"] = status

        cursor = self.recommendations.find(query).sort("created_at", -1).limit(limit)
        recs = []
        async for rec in cursor:
            rec["_id"] = str(rec["_id"])
            recs.append(rec)
        return recs

    async def get_all_recommendations(self, status: Optional[str] = None, limit: int = 100) -> List[dict]:
        """Get all recommendations"""
        query = {}
        if status:
            query["status"] = status

        cursor = self.recommendations.find(query).sort("created_at", -1).limit(limit)
        recs = []
        async for rec in cursor:
            rec["_id"] = str(rec["_id"])
            recs.append(rec)
        return recs

    async def review_recommendation(self, rec_id: str, status: str, reviewed_by: str, notes: str = None) -> Optional[dict]:
        """Review/accept/reject a recommendation"""
        try:
            result = await self.recommendations.find_one_and_update(
                {"_id": ObjectId(rec_id)},
                {"$set": {
                    "status": status,
                    "reviewed_by": reviewed_by,
                    "reviewed_at": datetime.utcnow(),
                    "notes": notes
                }},
                return_document=True
            )
            if result:
                result["_id"] = str(result["_id"])
            return result
        except Exception as e:
            logger.error(f"Error reviewing recommendation {rec_id}: {e}")
            return None
