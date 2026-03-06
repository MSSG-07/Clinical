"""
Clinical Guardian - Dashboard API Endpoints
Aggregated data for the frontend dashboard.
"""
from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from app.services.patient_service import PatientService
from app.services.alert_service import AlertService
from app.services.workflow_service import WorkflowService
from datetime import datetime

router = APIRouter()


@router.get("/overview")
async def dashboard_overview(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get dashboard overview with all summary data"""
    patient_service = PatientService(db)
    alert_service = AlertService(db)
    workflow_service = WorkflowService(db)

    # Patient stats
    total_patients = await patient_service.get_patient_count()
    active_patients = await patient_service.get_patient_count("active")
    critical_patients = await patient_service.get_patient_count("critical")

    # Alert stats
    alert_stats = await alert_service.get_alert_stats()

    # Workflow metrics
    workflow_metrics = await workflow_service.get_workflow_metrics()

    # Recent critical alerts
    critical_alerts = await alert_service.get_all_alerts(
        acknowledged=False, severity="emergency", limit=10
    ) + await alert_service.get_all_alerts(
        acknowledged=False, severity="critical", limit=10
    )

    # Recent recommendations
    pending_recs = await alert_service.get_all_recommendations(status="pending", limit=10)

    # Get patient summaries for critical patients
    critical_patient_list = await patient_service.get_all_patients(status="critical", limit=10)
    patient_summaries = []
    for p in critical_patient_list:
        summary = await patient_service.get_patient_summary(p["patient_id"])
        if summary:
            patient_summaries.append(summary.model_dump())

    return {
        "timestamp": datetime.utcnow().isoformat(),
        "patients": {
            "total": total_patients,
            "active": active_patients,
            "critical": critical_patients,
        },
        "alerts": alert_stats.model_dump(),
        "workflow": workflow_metrics.model_dump(),
        "critical_alerts": critical_alerts[:10],
        "pending_recommendations": pending_recs,
        "critical_patients": patient_summaries,
    }


@router.get("/patient/{patient_id}/overview")
async def patient_dashboard(patient_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get comprehensive patient dashboard data"""
    from app.services.vitals_service import VitalsService
    from app.services.medication_service import MedicationService
    from app.services.lab_service import LabService
    from app.rule_engine.engine import rule_engine

    patient_service = PatientService(db)
    vitals_service = VitalsService(db)
    medication_service = MedicationService(db)
    lab_service = LabService(db)
    alert_service = AlertService(db)
    workflow_service = WorkflowService(db)

    # Patient info
    patient = await patient_service.get_patient(patient_id)
    if not patient:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Patient not found")

    summary = await patient_service.get_patient_summary(patient_id)

    # Latest vitals
    latest_vitals = await vitals_service.get_latest_vitals(patient_id)

    # Vital trends
    vital_types = ["heart_rate", "systolic_bp", "temperature", "oxygen_saturation", "respiratory_rate"]
    trends = {}
    for vt in vital_types:
        trend = await vitals_service.get_vital_trends(patient_id, vt, hours=24)
        trends[vt] = trend.model_dump()

    # Medications
    medications = await medication_service.get_patient_medications(patient_id, status="active")

    # Lab results
    labs = await lab_service.get_patient_labs(patient_id, limit=20)

    # Alerts
    active_alerts = await alert_service.get_patient_alerts(patient_id, acknowledged=False)
    alert_stats = await alert_service.get_alert_stats(patient_id)

    # Recommendations
    recommendations = await alert_service.get_patient_recommendations(patient_id, status="pending")

    # Risk Radar
    full_data = await patient_service.get_full_patient_data(patient_id)
    risk_radar = await rule_engine.calculate_risk_radar(full_data) if full_data else None

    # Clinical Timeline
    timeline = await workflow_service.get_clinical_timeline(patient_id, limit=50)

    return {
        "patient": patient,
        "summary": summary.model_dump() if summary else None,
        "latest_vitals": latest_vitals,
        "vital_trends": trends,
        "medications": medications,
        "lab_results": labs,
        "active_alerts": active_alerts,
        "alert_stats": alert_stats.model_dump(),
        "recommendations": recommendations,
        "risk_radar": risk_radar.model_dump() if risk_radar else None,
        "clinical_timeline": timeline,
    }
