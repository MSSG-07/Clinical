"""
Clinical Guardian - Alerts & Recommendations API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from app.models.alert import AlertAcknowledge
from app.models.recommendation import RecommendationReview
from app.services.alert_service import AlertService

router = APIRouter()


# ---- ALERTS ----

@router.get("/")
async def get_all_alerts(
    acknowledged: Optional[bool] = None,
    severity: Optional[str] = None,
    limit: int = Query(100, ge=1, le=500),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = AlertService(db)
    return await service.get_all_alerts(acknowledged, severity, limit)


@router.get("/stats")
async def get_alert_stats(
    patient_id: Optional[str] = None,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get alert statistics (total, by severity, by category)"""
    service = AlertService(db)
    return await service.get_alert_stats(patient_id)


@router.get("/patient/{patient_id}")
async def get_patient_alerts(
    patient_id: str,
    acknowledged: Optional[bool] = None,
    severity: Optional[str] = None,
    limit: int = Query(50, ge=1, le=200),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = AlertService(db)
    return await service.get_patient_alerts(patient_id, acknowledged, severity, limit)


@router.put("/{alert_id}/acknowledge")
async def acknowledge_alert(
    alert_id: str,
    ack: AlertAcknowledge,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = AlertService(db)
    result = await service.acknowledge_alert(alert_id, ack.acknowledged_by, ack.notes)
    if not result:
        raise HTTPException(status_code=404, detail="Alert not found")
    return result


@router.put("/{alert_id}/resolve")
async def resolve_alert(
    alert_id: str,
    notes: Optional[str] = None,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = AlertService(db)
    result = await service.resolve_alert(alert_id, notes)
    if not result:
        raise HTTPException(status_code=404, detail="Alert not found")
    return result


# ---- RECOMMENDATIONS ----

@router.get("/recommendations")
async def get_all_recommendations(
    status: Optional[str] = None,
    limit: int = Query(100, ge=1, le=500),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = AlertService(db)
    return await service.get_all_recommendations(status, limit)


@router.get("/recommendations/patient/{patient_id}")
async def get_patient_recommendations(
    patient_id: str,
    status: Optional[str] = None,
    limit: int = Query(50, ge=1, le=200),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = AlertService(db)
    return await service.get_patient_recommendations(patient_id, status, limit)


@router.put("/recommendations/{rec_id}/review")
async def review_recommendation(
    rec_id: str,
    review: RecommendationReview,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    service = AlertService(db)
    result = await service.review_recommendation(rec_id, review.status, review.reviewed_by, review.notes)
    if not result:
        raise HTTPException(status_code=404, detail="Recommendation not found")
    return result
