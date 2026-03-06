"""
Clinical Guardian - Lab Results API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from app.models.lab_results import LabTest
from app.services.lab_service import LabService

router = APIRouter()


@router.post("/")
async def add_lab_result(lab: LabTest, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Add a lab result - automatically evaluates against clinical rules"""
    service = LabService(db)
    return await service.add_lab_result(lab)


@router.get("/{patient_id}")
async def get_patient_labs(
    patient_id: str,
    category: Optional[str] = None,
    limit: int = Query(50, ge=1, le=200),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = LabService(db)
    return await service.get_patient_labs(patient_id, category, limit)


@router.get("/{patient_id}/history/{test_name}")
async def get_lab_history(
    patient_id: str,
    test_name: str,
    limit: int = Query(20, ge=1, le=100),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get historical values for a specific lab test"""
    service = LabService(db)
    return await service.get_lab_history(patient_id, test_name, limit)


@router.get("/reference-ranges/all")
async def get_reference_ranges():
    """Get all lab reference ranges"""
    from app.models.lab_results import LAB_REFERENCE_RANGES
    return LAB_REFERENCE_RANGES
