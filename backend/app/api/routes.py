"""
Clinical Guardian - API Router Aggregator
"""
from fastapi import APIRouter
from app.api.patients import router as patients_router
from app.api.vitals import router as vitals_router
from app.api.medications import router as medications_router
from app.api.labs import router as labs_router
from app.api.alerts import router as alerts_router
from app.api.workflow import router as workflow_router
from app.api.dashboard import router as dashboard_router
from app.api.seed import router as seed_router

api_router = APIRouter()

api_router.include_router(patients_router, prefix="/patients", tags=["Patients"])
api_router.include_router(vitals_router, prefix="/vitals", tags=["Vital Signs"])
api_router.include_router(medications_router, prefix="/medications", tags=["Medications"])
api_router.include_router(labs_router, prefix="/labs", tags=["Lab Results"])
api_router.include_router(alerts_router, prefix="/alerts", tags=["Clinical Alerts"])
api_router.include_router(workflow_router, prefix="/workflow", tags=["Workflow & Timeline"])
api_router.include_router(dashboard_router, prefix="/dashboard", tags=["Dashboard"])
api_router.include_router(seed_router, prefix="/seed", tags=["Demo Data"])
