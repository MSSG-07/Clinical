"""
Clinical Guardian - Workflow & Timeline API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from app.models.workflow import WorkflowEvent
from app.services.workflow_service import WorkflowService
from app.rule_engine.engine import rule_engine

router = APIRouter()


@router.post("/events")
async def add_workflow_event(event: WorkflowEvent, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Add a workflow event (admission, transfer, procedure, etc.)"""
    service = WorkflowService(db)
    return await service.add_workflow_event(event)


@router.get("/events/{patient_id}")
async def get_patient_workflow(
    patient_id: str,
    limit: int = Query(50, ge=1, le=200),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = WorkflowService(db)
    return await service.get_patient_workflow(patient_id, limit)


@router.get("/timeline/{patient_id}")
async def get_clinical_timeline(
    patient_id: str,
    limit: int = Query(100, ge=1, le=500),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get full clinical decision timeline for a patient"""
    service = WorkflowService(db)
    return await service.get_clinical_timeline(patient_id, limit)


@router.get("/metrics")
async def get_workflow_metrics(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get hospital workflow efficiency metrics"""
    service = WorkflowService(db)
    return await service.get_workflow_metrics()


@router.get("/risk-radar/{patient_id}")
async def get_risk_radar(patient_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get multi-dimensional risk radar for a patient"""
    from app.services.patient_service import PatientService
    patient_service = PatientService(db)
    patient_data = await patient_service.get_full_patient_data(patient_id)
    if not patient_data:
        raise HTTPException(status_code=404, detail="Patient not found")
    return await rule_engine.calculate_risk_radar(patient_data)
