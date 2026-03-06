"""
Clinical Guardian - Vitals API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from app.models.vitals import VitalSign
from app.services.vitals_service import VitalsService

router = APIRouter()


@router.post("/")
async def record_vitals(vitals: VitalSign, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Record new vital signs - automatically triggers clinical rule evaluation"""
    service = VitalsService(db)
    return await service.record_vitals(vitals)


@router.get("/{patient_id}/latest")
async def get_latest_vitals(patient_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    service = VitalsService(db)
    vitals = await service.get_latest_vitals(patient_id)
    if not vitals:
        raise HTTPException(status_code=404, detail="No vitals found for this patient")
    return vitals


@router.get("/{patient_id}/history")
async def get_vitals_history(
    patient_id: str,
    hours: int = Query(24, ge=1, le=168),
    limit: int = Query(100, ge=1, le=500),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = VitalsService(db)
    return await service.get_vitals_history(patient_id, hours, limit)


@router.get("/{patient_id}/trends/{vital_type}")
async def get_vital_trends(
    patient_id: str,
    vital_type: str,
    hours: int = Query(24, ge=1, le=168),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get trend data for a specific vital sign (e.g., heart_rate, temperature)"""
    valid_types = ["heart_rate", "systolic_bp", "diastolic_bp", "temperature",
                   "respiratory_rate", "oxygen_saturation", "blood_glucose"]
    if vital_type not in valid_types:
        raise HTTPException(status_code=400, detail=f"Invalid vital type. Valid: {valid_types}")
    service = VitalsService(db)
    return await service.get_vital_trends(patient_id, vital_type, hours)
