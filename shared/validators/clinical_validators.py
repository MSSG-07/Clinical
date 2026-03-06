"""
Clinical Guardian - Clinical Data Validators
"""
import re
from datetime import datetime, date
from typing import Optional


def validate_mrn(mrn: str) -> bool:
    """Validate Medical Record Number format"""
    pattern = r'^MRN-\d{6,10}$'
    return bool(re.match(pattern, mrn))


def validate_vitals(heart_rate: Optional[float] = None,
                    systolic_bp: Optional[float] = None,
                    diastolic_bp: Optional[float] = None,
                    temperature: Optional[float] = None,
                    respiratory_rate: Optional[float] = None,
                    oxygen_saturation: Optional[float] = None) -> dict:
    """Validate vital signs are within physiologically possible ranges"""
    errors = []

    if heart_rate is not None and not (20 <= heart_rate <= 300):
        errors.append(f"Heart rate {heart_rate} is outside physiological range (20-300 bpm)")

    if systolic_bp is not None and not (40 <= systolic_bp <= 300):
        errors.append(f"Systolic BP {systolic_bp} is outside physiological range (40-300 mmHg)")

    if diastolic_bp is not None and not (20 <= diastolic_bp <= 200):
        errors.append(f"Diastolic BP {diastolic_bp} is outside physiological range (20-200 mmHg)")

    if systolic_bp is not None and diastolic_bp is not None:
        if diastolic_bp >= systolic_bp:
            errors.append("Diastolic BP cannot be >= Systolic BP")

    if temperature is not None and not (25.0 <= temperature <= 45.0):
        errors.append(f"Temperature {temperature} is outside physiological range (25-45°C)")

    if respiratory_rate is not None and not (4 <= respiratory_rate <= 60):
        errors.append(f"Respiratory rate {respiratory_rate} is outside physiological range (4-60/min)")

    if oxygen_saturation is not None and not (0 <= oxygen_saturation <= 100):
        errors.append(f"SpO2 {oxygen_saturation} is outside valid range (0-100%)")

    return {"valid": len(errors) == 0, "errors": errors}


def validate_date_of_birth(dob: str) -> dict:
    """Validate date of birth"""
    errors = []
    try:
        dob_date = datetime.strptime(dob, "%Y-%m-%d").date()
        if dob_date > date.today():
            errors.append("Date of birth cannot be in the future")
        if dob_date.year < 1900:
            errors.append("Date of birth year must be after 1900")
    except ValueError:
        errors.append("Invalid date format. Use YYYY-MM-DD")

    return {"valid": len(errors) == 0, "errors": errors}


def validate_medication_dosage(dosage: str) -> bool:
    """Validate medication dosage format (e.g., '500mg', '10mL')"""
    pattern = r'^\d+(\.\d+)?\s*(mg|g|mcg|mL|L|units|IU)$'
    return bool(re.match(pattern, dosage, re.IGNORECASE))
