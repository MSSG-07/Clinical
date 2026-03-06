"""
Clinical Guardian - Patient API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from app.models.patient import PatientCreate
from app.services.patient_service import PatientService

router = APIRouter()


@router.post("/", status_code=201)
async def create_patient(patient: PatientCreate, db: AsyncIOMotorDatabase = Depends(get_database)):
    service = PatientService(db)
    existing = await service.get_patient(patient.patient_id)
    if existing:
        raise HTTPException(status_code=409, detail="Patient ID already exists")
    return await service.create_patient(patient)


@router.get("/")
async def list_patients(
    skip: int = 0, limit: int = 50,
    status: Optional[str] = None,
    department: Optional[str] = None,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = PatientService(db)
    patients = await service.get_all_patients(skip, limit, status, department)
    total = await service.get_patient_count(status)
    return {"patients": patients, "total": total, "skip": skip, "limit": limit}


@router.get("/{patient_id}")
async def get_patient(patient_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    service = PatientService(db)
    patient = await service.get_patient(patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.get("/{patient_id}/summary")
async def get_patient_summary(patient_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    service = PatientService(db)
    summary = await service.get_patient_summary(patient_id)
    if not summary:
        raise HTTPException(status_code=404, detail="Patient not found")
    return summary


@router.get("/{patient_id}/full")
async def get_full_patient_data(patient_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get complete patient data including vitals, meds, labs"""
    service = PatientService(db)
    data = await service.get_full_patient_data(patient_id)
    if not data:
        raise HTTPException(status_code=404, detail="Patient not found")
    return data


@router.put("/{patient_id}")
async def update_patient(patient_id: str, update_data: dict, db: AsyncIOMotorDatabase = Depends(get_database)):
    service = PatientService(db)
    result = await service.update_patient(patient_id, update_data)
    if not result:
        raise HTTPException(status_code=404, detail="Patient not found")
    return result


@router.delete("/{patient_id}")
async def delete_patient(patient_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    service = PatientService(db)
    success = await service.delete_patient(patient_id)
    if not success:
        raise HTTPException(status_code=404, detail="Patient not found")
    return {"message": f"Patient {patient_id} deleted successfully"}
