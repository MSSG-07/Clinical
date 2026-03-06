"""
Clinical Guardian - Medication Models
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class MedicationStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    DISCONTINUED = "discontinued"
    ON_HOLD = "on_hold"


class DrugInteractionSeverity(str, Enum):
    MINOR = "minor"
    MODERATE = "moderate"
    MAJOR = "major"
    CONTRAINDICATED = "contraindicated"


class Medication(BaseModel):
    patient_id: str
    drug_name: str
    generic_name: Optional[str] = None
    drug_code: Optional[str] = None  # RxNorm or NDC code
    dosage: str
    frequency: str
    route: str = "oral"  # oral, IV, IM, topical, etc.
    start_date: datetime
    end_date: Optional[datetime] = None
    prescribed_by: str
    status: MedicationStatus = MedicationStatus.ACTIVE
    indication: Optional[str] = None
    notes: Optional[str] = None
    refills: int = 0


class MedicationResponse(Medication):
    id: Optional[str] = Field(None, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    interaction_warnings: List[dict] = []
    allergy_warnings: List[str] = []

    class Config:
        populate_by_name = True


class DrugInteraction(BaseModel):
    """Drug-Drug Interaction Record"""
    drug_a: str
    drug_b: str
    severity: DrugInteractionSeverity
    description: str
    clinical_effect: str
    recommendation: str
    evidence_level: str = "established"  # established, probable, suspected


class AllergyCheck(BaseModel):
    """Allergy verification result"""
    drug_name: str
    patient_id: str
    has_allergy: bool = False
    allergen_match: Optional[str] = None
    reaction: Optional[str] = None
    severity: Optional[str] = None
    recommendation: str = ""


# Known drug interaction database (embedded for demo - in production, use external API)
DRUG_INTERACTIONS_DB: List[DrugInteraction] = [
    DrugInteraction(
        drug_a="Warfarin", drug_b="Aspirin",
        severity=DrugInteractionSeverity.MAJOR,
        description="Increased risk of bleeding",
        clinical_effect="Co-administration increases anticoagulant effect and risk of hemorrhage",
        recommendation="Avoid combination or monitor INR closely. Consider alternative antiplatelet therapy."
    ),
    DrugInteraction(
        drug_a="Metformin", drug_b="Contrast Dye",
        severity=DrugInteractionSeverity.MAJOR,
        description="Risk of lactic acidosis",
        clinical_effect="Iodinated contrast media can impair renal function, increasing metformin accumulation",
        recommendation="Discontinue metformin 48 hours before and after contrast administration"
    ),
    DrugInteraction(
        drug_a="ACE Inhibitor", drug_b="Potassium Supplement",
        severity=DrugInteractionSeverity.MODERATE,
        description="Risk of hyperkalemia",
        clinical_effect="ACE inhibitors reduce aldosterone, increasing potassium retention",
        recommendation="Monitor serum potassium levels regularly"
    ),
    DrugInteraction(
        drug_a="SSRI", drug_b="MAO Inhibitor",
        severity=DrugInteractionSeverity.CONTRAINDICATED,
        description="Risk of serotonin syndrome",
        clinical_effect="Life-threatening serotonin toxicity with hyperthermia, rigidity, and autonomic instability",
        recommendation="Absolutely contraindicated. Allow 14-day washout period between agents."
    ),
    DrugInteraction(
        drug_a="Simvastatin", drug_b="Amiodarone",
        severity=DrugInteractionSeverity.MAJOR,
        description="Increased risk of rhabdomyolysis",
        clinical_effect="Amiodarone inhibits CYP3A4, increasing statin levels and muscle toxicity risk",
        recommendation="Limit simvastatin to 20mg/day or switch to pravastatin/rosuvastatin"
    ),
    DrugInteraction(
        drug_a="Digoxin", drug_b="Amiodarone",
        severity=DrugInteractionSeverity.MAJOR,
        description="Digoxin toxicity risk",
        clinical_effect="Amiodarone increases digoxin plasma levels by 70-100%",
        recommendation="Reduce digoxin dose by 50% and monitor levels"
    ),
    DrugInteraction(
        drug_a="Ciprofloxacin", drug_b="Theophylline",
        severity=DrugInteractionSeverity.MAJOR,
        description="Theophylline toxicity risk",
        clinical_effect="Ciprofloxacin inhibits theophylline metabolism via CYP1A2",
        recommendation="Monitor theophylline levels; consider dose reduction or alternative antibiotic"
    ),
    DrugInteraction(
        drug_a="Clopidogrel", drug_b="Omeprazole",
        severity=DrugInteractionSeverity.MODERATE,
        description="Reduced antiplatelet effect",
        clinical_effect="Omeprazole inhibits CYP2C19-mediated activation of clopidogrel",
        recommendation="Use pantoprazole instead of omeprazole"
    ),
    DrugInteraction(
        drug_a="Lithium", drug_b="NSAIDs",
        severity=DrugInteractionSeverity.MAJOR,
        description="Lithium toxicity risk",
        clinical_effect="NSAIDs reduce renal lithium clearance, increasing serum levels",
        recommendation="Monitor lithium levels closely; consider acetaminophen as alternative"
    ),
    DrugInteraction(
        drug_a="Insulin", drug_b="Beta Blocker",
        severity=DrugInteractionSeverity.MODERATE,
        description="Masked hypoglycemia symptoms",
        clinical_effect="Beta blockers may mask tachycardia and tremor symptoms of hypoglycemia",
        recommendation="Use cardioselective beta blockers; increase blood glucose monitoring frequency"
    ),
]
