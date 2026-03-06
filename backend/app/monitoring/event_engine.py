"""
Clinical Guardian - Event-Driven Monitoring Engine
Continuously monitors patient data and triggers alerts automatically.
"""
import asyncio
from datetime import datetime
from app.core.config import settings
from app.core.database import mongodb
from app.rule_engine.engine import rule_engine
from app.services.patient_service import PatientService
import logging

logger = logging.getLogger(__name__)


class EventMonitor:
    """
    Event-driven monitoring system that periodically evaluates all active patients.
    Uses async task scheduling for real-time monitoring simulation.
    """

    def __init__(self):
        self._running = False
        self._task = None
        self._interval = settings.ALERT_CHECK_INTERVAL_SECONDS

    async def start(self):
        """Start the event monitoring loop"""
        self._running = True
        self._task = asyncio.create_task(self._monitoring_loop())
        logger.info(f"🔄 Event Monitor started (interval: {self._interval}s)")

    async def stop(self):
        """Stop the event monitor"""
        self._running = False
        if self._task:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
        logger.info("⏹️ Event Monitor stopped")

    async def _monitoring_loop(self):
        """Main monitoring loop - evaluates all active patients periodically"""
        while self._running:
            try:
                await asyncio.sleep(self._interval)
                await self._evaluate_all_patients()
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"❌ Monitoring error: {e}")
                await asyncio.sleep(5)

    async def _evaluate_all_patients(self):
        """Run rule engine evaluation on all active patients"""
        db = mongodb.get_db()
        if db is None:
            return

        patient_service = PatientService(db)

        # Get all active/critical patients
        patients = await patient_service.get_all_patients(status="active", limit=200)
        critical_patients = await patient_service.get_all_patients(status="critical", limit=100)
        all_patients = patients + critical_patients

        if not all_patients:
            return

        alert_count = 0
        for patient in all_patients:
            try:
                # Get full patient data
                full_data = await patient_service.get_full_patient_data(patient["patient_id"])
                if not full_data:
                    continue

                # Run full evaluation
                results = await rule_engine.full_patient_evaluation(full_data)

                # Save new alerts (avoid duplicates by checking recent alerts)
                for alert in results.get("alerts", []):
                    # Check if similar alert exists in last 30 minutes
                    existing = await db.alerts.find_one({
                        "patient_id": alert.patient_id,
                        "title": alert.title,
                        "is_acknowledged": False,
                        "created_at": {"$gte": datetime.utcnow().replace(
                            minute=datetime.utcnow().minute - 30 if datetime.utcnow().minute >= 30 else 0
                        )}
                    })
                    if not existing:
                        alert_dict = alert.model_dump()
                        alert_dict["created_at"] = datetime.utcnow()
                        alert_dict["is_acknowledged"] = False
                        await db.alerts.insert_one(alert_dict)
                        alert_count += 1

                # Update patient risk score from risk radar
                risk_radar = results.get("risk_radar")
                if risk_radar:
                    await db.patients.update_one(
                        {"patient_id": patient["patient_id"]},
                        {"$set": {
                            "risk_score": risk_radar.overall_risk,
                            "updated_at": datetime.utcnow()
                        }}
                    )

            except Exception as e:
                logger.error(f"Error evaluating patient {patient.get('patient_id')}: {e}")

        if alert_count > 0:
            logger.info(f"🔔 Monitoring cycle: {alert_count} new alerts generated for {len(all_patients)} patients")


# Singleton
event_monitor = EventMonitor()
