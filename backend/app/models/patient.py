"""
Clinical Guardian - Patient Models
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from enum import Enum


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class PatientStatus(str, Enum):
    ACTIVE = "active"
    DISCHARGED = "discharged"
    CRITICAL = "critical"
    STABLE = "stable"
    UNDER_OBSERVATION = "under_observation"


class EmergencyContact(BaseModel):
    name: str
    relationship: str
    phone: str


class InsuranceInfo(BaseModel):
    provider: str
    policy_number: str
    group_number: Optional[str] = None
    expiry_date: Optional[date] = None


class Allergy(BaseModel):
    allergen: str
    reaction: str
    severity: str = "moderate"  # mild, moderate, severe
    noted_date: Optional[datetime] = None


class Diagnosis(BaseModel):
    code: str  # ICD-10 code
    description: str
    diagnosed_date: datetime
    status: str = "active"  # active, resolved, chronic
    notes: Optional[str] = None


class PatientCreate(BaseModel):
    patient_id: str = Field(..., description="Unique patient identifier")
    first_name: str
    last_name: str
    date_of_birth: date
    gender: Gender
    blood_type: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[EmergencyContact] = None
    insurance: Optional[InsuranceInfo] = None
    allergies: List[Allergy] = []
    diagnoses: List[Diagnosis] = []
    medical_history: List[str] = []
    status: PatientStatus = PatientStatus.ACTIVE
    admission_date: Optional[datetime] = None
    department: Optional[str] = None
    attending_physician: Optional[str] = None
    room_number: Optional[str] = None
    notes: Optional[str] = None


class PatientResponse(PatientCreate):
    id: Optional[str] = Field(None, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    risk_score: Optional[float] = 0.0

    class Config:
        populate_by_name = True
        json_encoders = {datetime: lambda v: v.isoformat()}


class PatientSummary(BaseModel):
    patient_id: str
    name: str
    age: int
    gender: str
    status: str
    department: Optional[str] = None
    risk_score: float = 0.0
    active_alerts: int = 0
    room_number: Optional[str] = None
