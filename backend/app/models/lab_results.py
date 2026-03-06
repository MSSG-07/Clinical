"""
Clinical Guardian - Lab Results Models
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class LabResultStatus(str, Enum):
    NORMAL = "normal"
    ABNORMAL = "abnormal"
    CRITICAL = "critical"
    PENDING = "pending"


class LabTest(BaseModel):
    patient_id: str
    test_name: str
    test_code: Optional[str] = None  # LOINC code
    category: str = "general"  # hematology, chemistry, microbiology, etc.
    value: float
    unit: str
    reference_range_low: Optional[float] = None
    reference_range_high: Optional[float] = None
    status: LabResultStatus = LabResultStatus.PENDING
    test_date: datetime = Field(default_factory=datetime.utcnow)
    ordered_by: Optional[str] = None
    lab_name: Optional[str] = None
    notes: Optional[str] = None
    specimen_type: Optional[str] = None  # blood, urine, etc.


class LabTestResponse(LabTest):
    id: Optional[str] = Field(None, alias="_id")
    is_abnormal: bool = False
    abnormal_direction: Optional[str] = None  # high, low
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True


class LabPanel(BaseModel):
    """Group of related lab tests"""
    panel_name: str
    tests: List[LabTestResponse]
    patient_id: str
    ordered_date: datetime


# Common lab reference ranges
LAB_REFERENCE_RANGES = {
    "WBC": {"low": 4.5, "high": 11.0, "unit": "x10^9/L", "category": "hematology"},
    "RBC": {"low": 4.5, "high": 5.5, "unit": "x10^12/L", "category": "hematology"},
    "Hemoglobin": {"low": 12.0, "high": 17.5, "unit": "g/dL", "category": "hematology"},
    "Hematocrit": {"low": 36.0, "high": 54.0, "unit": "%", "category": "hematology"},
    "Platelets": {"low": 150, "high": 400, "unit": "x10^9/L", "category": "hematology"},
    "Glucose": {"low": 70, "high": 100, "unit": "mg/dL", "category": "chemistry"},
    "BUN": {"low": 7, "high": 20, "unit": "mg/dL", "category": "chemistry"},
    "Creatinine": {"low": 0.6, "high": 1.2, "unit": "mg/dL", "category": "chemistry"},
    "Sodium": {"low": 136, "high": 145, "unit": "mEq/L", "category": "chemistry"},
    "Potassium": {"low": 3.5, "high": 5.0, "unit": "mEq/L", "category": "chemistry"},
    "Chloride": {"low": 98, "high": 106, "unit": "mEq/L", "category": "chemistry"},
    "CO2": {"low": 23, "high": 29, "unit": "mEq/L", "category": "chemistry"},
    "Calcium": {"low": 8.5, "high": 10.5, "unit": "mg/dL", "category": "chemistry"},
    "ALT": {"low": 7, "high": 56, "unit": "U/L", "category": "chemistry"},
    "AST": {"low": 10, "high": 40, "unit": "U/L", "category": "chemistry"},
    "Bilirubin": {"low": 0.1, "high": 1.2, "unit": "mg/dL", "category": "chemistry"},
    "Albumin": {"low": 3.5, "high": 5.5, "unit": "g/dL", "category": "chemistry"},
    "Lactate": {"low": 0.5, "high": 2.0, "unit": "mmol/L", "category": "chemistry"},
    "Procalcitonin": {"low": 0.0, "high": 0.1, "unit": "ng/mL", "category": "chemistry"},
    "CRP": {"low": 0.0, "high": 10.0, "unit": "mg/L", "category": "chemistry"},
    "Troponin": {"low": 0.0, "high": 0.04, "unit": "ng/mL", "category": "cardiac"},
    "BNP": {"low": 0, "high": 100, "unit": "pg/mL", "category": "cardiac"},
    "INR": {"low": 0.8, "high": 1.1, "unit": "", "category": "coagulation"},
    "PT": {"low": 11, "high": 13.5, "unit": "seconds", "category": "coagulation"},
    "aPTT": {"low": 25, "high": 35, "unit": "seconds", "category": "coagulation"},
    "D-Dimer": {"low": 0, "high": 500, "unit": "ng/mL", "category": "coagulation"},
    "TSH": {"low": 0.4, "high": 4.0, "unit": "mIU/L", "category": "endocrine"},
    "HbA1c": {"low": 4.0, "high": 5.6, "unit": "%", "category": "endocrine"},
}
