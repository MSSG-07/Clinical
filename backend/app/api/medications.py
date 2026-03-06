"""
Clinical Guardian - Medications API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from app.models.medication import Medication
from app.services.medication_service import MedicationService

router = APIRouter()


@router.post("/prescribe")
async def prescribe_medication(
    medication: Medication,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Prescribe a medication - automatically checks drug interactions and allergies"""
    service = MedicationService(db)
    return await service.prescribe_medication(medication)


@router.get("/{patient_id}")
async def get_patient_medications(
    patient_id: str,
    status: Optional[str] = None,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = MedicationService(db)
    return await service.get_patient_medications(patient_id, status)


@router.put("/{patient_id}/{drug_name}/status")
async def update_medication_status(
    patient_id: str,
    drug_name: str,
    new_status: str = Query(..., regex="^(active|completed|discontinued|on_hold)$"),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = MedicationService(db)
    result = await service.update_medication_status(patient_id, drug_name, new_status)
    if not result:
        raise HTTPException(status_code=404, detail="Active medication not found")
    return result


@router.get("/{patient_id}/check/{drug_name}")
async def check_drug_safety(
    patient_id: str,
    drug_name: str,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Pre-check drug safety before prescribing (interactions + allergies)"""
    service = MedicationService(db)
    return await service.check_drug_safety(drug_name, patient_id)
