"""
Clinical Guardian - Clinical Alert Models
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class AlertSeverity(str, Enum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"
    EMERGENCY = "emergency"


class AlertCategory(str, Enum):
    VITAL_SIGN = "vital_sign"
    MEDICATION = "medication"
    LAB_RESULT = "lab_result"
    DRUG_INTERACTION = "drug_interaction"
    ALLERGY = "allergy"
    SEPSIS_RISK = "sepsis_risk"
    DETERIORATION = "deterioration"
    WORKFLOW = "workflow"
    FALL_RISK = "fall_risk"
    READMISSION_RISK = "readmission_risk"


class AlertCreate(BaseModel):
    patient_id: str
    title: str
    message: str
    severity: AlertSeverity
    category: AlertCategory
    source: str = "rule_engine"
    indicators: List[str] = []  # Medical indicators that triggered the alert
    evidence: Optional[str] = None  # Clinical evidence/guideline reference
    recommended_action: Optional[str] = None
    related_data: Optional[dict] = None  # Contextual data (e.g., vital values)
    auto_generated: bool = True


class AlertResponse(AlertCreate):
    id: Optional[str] = Field(None, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    is_acknowledged: bool = False
    acknowledged_by: Optional[str] = None
    acknowledged_at: Optional[datetime] = None
    is_resolved: bool = False
    resolved_at: Optional[datetime] = None
    resolution_notes: Optional[str] = None

    class Config:
        populate_by_name = True


class AlertAcknowledge(BaseModel):
    acknowledged_by: str
    notes: Optional[str] = None


class AlertStats(BaseModel):
    total_alerts: int = 0
    critical_count: int = 0
    warning_count: int = 0
    emergency_count: int = 0
    info_count: int = 0
    unacknowledged: int = 0
    by_category: dict = {}
