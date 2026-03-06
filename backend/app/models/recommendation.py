"""
Clinical Guardian - Clinical Recommendation Models
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class RecommendationPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class RecommendationCategory(str, Enum):
    MEDICATION = "medication"
    DIAGNOSTIC = "diagnostic"
    MONITORING = "monitoring"
    PROCEDURE = "procedure"
    LIFESTYLE = "lifestyle"
    REFERRAL = "referral"
    PREVENTION = "prevention"


class RecommendationStatus(str, Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    DEFERRED = "deferred"
    COMPLETED = "completed"


class RecommendationCreate(BaseModel):
    patient_id: str
    title: str
    description: str
    priority: RecommendationPriority
    category: RecommendationCategory
    rationale: str  # Why this recommendation is made
    evidence_source: Optional[str] = None  # Clinical guideline reference
    suggested_actions: List[str] = []
    contraindications: List[str] = []
    related_alert_id: Optional[str] = None
    auto_generated: bool = True


class RecommendationResponse(RecommendationCreate):
    id: Optional[str] = Field(None, alias="_id")
    status: RecommendationStatus = RecommendationStatus.PENDING
    created_at: datetime = Field(default_factory=datetime.utcnow)
    reviewed_by: Optional[str] = None
    reviewed_at: Optional[datetime] = None
    notes: Optional[str] = None

    class Config:
        populate_by_name = True


class RecommendationReview(BaseModel):
    status: RecommendationStatus
    reviewed_by: str
    notes: Optional[str] = None
