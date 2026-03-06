"""
Clinical Guardian - Workflow Service
"""
from typing import List, Optional
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.workflow import WorkflowEvent, WorkflowMetrics, ClinicalTimelineEntry
import logging

logger = logging.getLogger(__name__)


class WorkflowService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.events = db.workflow_events
        self.timeline = db.clinical_timeline

    async def add_workflow_event(self, event: WorkflowEvent) -> dict:
        """Add a workflow event"""
        event_dict = event.model_dump()
        event_dict["created_at"] = datetime.utcnow()

        # Calculate delay if expected time is provided
        if event.expected_time and event.actual_time:
            delay = (event.actual_time - event.expected_time).total_seconds() / 60
            event_dict["delay_minutes"] = int(delay)
            if delay > 60:
                event_dict["status"] = "critical_delay"
            elif delay > 15:
                event_dict["status"] = "delayed"

        result = await self.events.insert_one(event_dict)
        event_dict["_id"] = str(result.inserted_id)

        # Also add to clinical timeline
        await self.timeline.insert_one({
            "patient_id": event.patient_id,
            "timestamp": event.timestamp,
            "event_type": event.event_type.value,
            "title": f"Workflow: {event.event_type.value.replace('_', ' ').title()}",
            "description": event.description,
            "category": "workflow",
            "source": event.performed_by or "system"
        })

        return event_dict

    async def get_patient_workflow(self, patient_id: str, limit: int = 50) -> List[dict]:
        """Get workflow events for a patient"""
        cursor = self.events.find({"patient_id": patient_id}).sort("timestamp", -1).limit(limit)
        events = []
        async for event in cursor:
            event["_id"] = str(event["_id"])
            events.append(event)
        return events

    async def get_clinical_timeline(self, patient_id: str, limit: int = 100) -> List[dict]:
        """Get full clinical timeline for a patient"""
        cursor = self.timeline.find(
            {"patient_id": patient_id}
        ).sort("timestamp", -1).limit(limit)

        entries = []
        async for entry in cursor:
            entry["_id"] = str(entry["_id"])
            entries.append(entry)
        return entries

    async def get_workflow_metrics(self) -> WorkflowMetrics:
        """Get hospital workflow efficiency metrics"""
        total_patients = await self.db.patients.count_documents({"status": {"$in": ["active", "critical"]}})

        # Count delayed events
        delayed = await self.events.count_documents({"status": "delayed"})
        critical_delays = await self.events.count_documents({"status": "critical_delay"})

        # Pending lab orders
        pending_orders = await self.events.count_documents({
            "event_type": "lab_order",
            "status": {"$ne": "completed"}
        })

        # Average time-to-treatment (from admission to first medication)
        pipeline = [
            {"$match": {"event_type": {"$in": ["admission", "medication_admin"]}}},
            {"$group": {
                "_id": "$patient_id",
                "admission_time": {"$min": {"$cond": [{"$eq": ["$event_type", "admission"]}, "$timestamp", None]}},
                "first_med_time": {"$min": {"$cond": [{"$eq": ["$event_type", "medication_admin"]}, "$timestamp", None]}}
            }},
            {"$match": {"admission_time": {"$ne": None}, "first_med_time": {"$ne": None}}}
        ]

        treatments = []
        async for doc in self.events.aggregate(pipeline):
            if doc.get("admission_time") and doc.get("first_med_time"):
                diff = (doc["first_med_time"] - doc["admission_time"]).total_seconds() / 60
                treatments.append(diff)

        avg_treatment = sum(treatments) / len(treatments) if treatments else None

        # Department load
        dept_pipeline = [
            {"$match": {"status": {"$in": ["active", "critical"]}}},
            {"$group": {"_id": "$department", "count": {"$sum": 1}}}
        ]
        department_load = {}
        async for doc in self.db.patients.aggregate(dept_pipeline):
            if doc["_id"]:
                department_load[doc["_id"]] = doc["count"]

        # Identify bottlenecks
        bottlenecks = []
        if critical_delays > 3:
            bottlenecks.append(f"High number of critical delays: {critical_delays}")
        if pending_orders > 10:
            bottlenecks.append(f"Backlog of pending orders: {pending_orders}")

        return WorkflowMetrics(
            total_patients=total_patients,
            avg_time_to_treatment=avg_treatment,
            pending_orders=pending_orders,
            delayed_events=delayed,
            critical_delays=critical_delays,
            department_load=department_load,
            bottlenecks=bottlenecks
        )
