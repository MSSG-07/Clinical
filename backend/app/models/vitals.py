"""
Clinical Guardian - Vital Signs Models
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class VitalStatus(str, Enum):
    NORMAL = "normal"
    WARNING = "warning"
    CRITICAL = "critical"


class VitalSign(BaseModel):
    """Individual vital sign reading"""
    patient_id: str
    heart_rate: Optional[float] = Field(None, description="BPM", ge=0, le=300)
    systolic_bp: Optional[float] = Field(None, description="mmHg", ge=0, le=300)
    diastolic_bp: Optional[float] = Field(None, description="mmHg", ge=0, le=200)
    temperature: Optional[float] = Field(None, description="°C", ge=30.0, le=45.0)
    respiratory_rate: Optional[float] = Field(None, description="breaths/min", ge=0, le=60)
    oxygen_saturation: Optional[float] = Field(None, description="SpO2 %", ge=0, le=100)
    blood_glucose: Optional[float] = Field(None, description="mg/dL", ge=0, le=700)
    pain_level: Optional[int] = Field(None, description="0-10 scale", ge=0, le=10)
    consciousness_level: Optional[str] = Field(None, description="AVPU scale: Alert, Voice, Pain, Unresponsive")
    recorded_at: datetime = Field(default_factory=datetime.utcnow)
    recorded_by: Optional[str] = None
    notes: Optional[str] = None


class VitalSignResponse(VitalSign):
    id: Optional[str] = Field(None, alias="_id")
    status: VitalStatus = VitalStatus.NORMAL
    abnormal_flags: List[str] = []

    class Config:
        populate_by_name = True


class VitalRanges(BaseModel):
    """Normal vital sign ranges"""
    heart_rate_min: float = 60
    heart_rate_max: float = 100
    systolic_bp_min: float = 90
    systolic_bp_max: float = 140
    diastolic_bp_min: float = 60
    diastolic_bp_max: float = 90
    temperature_min: float = 36.1
    temperature_max: float = 37.8
    respiratory_rate_min: float = 12
    respiratory_rate_max: float = 20
    oxygen_saturation_min: float = 95
    blood_glucose_min: float = 70
    blood_glucose_max: float = 140


class VitalTrend(BaseModel):
    """Vital sign trend data for visualization"""
    patient_id: str
    vital_type: str
    values: List[float]
    timestamps: List[datetime]
    trend_direction: str = "stable"  # rising, falling, stable, erratic
    average: float = 0.0
    min_value: float = 0.0
    max_value: float = 0.0
