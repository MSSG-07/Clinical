"""
Clinical Guardian - Workflow & Clinical Timeline Models
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class WorkflowEventType(str, Enum):
    ADMISSION = "admission"
    DISCHARGE = "discharge"
    TRANSFER = "transfer"
    CONSULTATION = "consultation"
    PROCEDURE = "procedure"
    MEDICATION_ADMIN = "medication_admin"
    LAB_ORDER = "lab_order"
    LAB_RESULT = "lab_result"
    IMAGING = "imaging"
    ASSESSMENT = "assessment"
    HANDOFF = "handoff"
    DELAY = "delay"
    ESCALATION = "escalation"


class WorkflowStatus(str, Enum):
    ON_TRACK = "on_track"
    DELAYED = "delayed"
    CRITICAL_DELAY = "critical_delay"
    COMPLETED = "completed"


class WorkflowEvent(BaseModel):
    patient_id: str
    event_type: WorkflowEventType
    description: str
    department: Optional[str] = None
    performed_by: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    expected_time: Optional[datetime] = None
    actual_time: Optional[datetime] = None
    delay_minutes: Optional[int] = None
    status: WorkflowStatus = WorkflowStatus.ON_TRACK
    notes: Optional[str] = None
    metadata: Optional[dict] = None


class WorkflowEventResponse(WorkflowEvent):
    id: Optional[str] = Field(None, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True


class ClinicalTimelineEntry(BaseModel):
    patient_id: str
    timestamp: datetime
    event_type: str
    title: str
    description: str
    severity: Optional[str] = None  # for alerts
    category: Optional[str] = None
    data: Optional[dict] = None
    source: str = "system"  # system, doctor, nurse, lab


class ClinicalTimelineResponse(ClinicalTimelineEntry):
    id: Optional[str] = Field(None, alias="_id")

    class Config:
        populate_by_name = True


class WorkflowMetrics(BaseModel):
    """Hospital workflow efficiency metrics"""
    total_patients: int = 0
    avg_time_to_treatment: Optional[float] = None  # minutes
    avg_lab_turnaround: Optional[float] = None  # minutes
    pending_orders: int = 0
    delayed_events: int = 0
    critical_delays: int = 0
    department_load: dict = {}
    bottlenecks: List[str] = []


class RiskRadar(BaseModel):
    """Multi-dimensional risk assessment for patient"""
    patient_id: str
    sepsis_risk: float = 0.0
    cardiac_risk: float = 0.0
    fall_risk: float = 0.0
    readmission_risk: float = 0.0
    medication_risk: float = 0.0
    infection_risk: float = 0.0
    deterioration_risk: float = 0.0
    overall_risk: float = 0.0
    risk_factors: List[str] = []
    last_updated: datetime = Field(default_factory=datetime.utcnow)
