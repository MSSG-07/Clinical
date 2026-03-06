"""
Clinical Guardian - Multi-Dimensional Risk Calculator
Calculates the Risk Radar for comprehensive patient risk assessment.
"""
from typing import Dict, Any, List
from datetime import datetime
from app.models.workflow import RiskRadar
import logging

logger = logging.getLogger(__name__)


class RiskCalculator:
    """
    Calculates multi-dimensional risk scores for the Risk Radar visualization.
    Each risk category is scored 0-100.
    """

    def calculate(self, patient_data: dict) -> RiskRadar:
        """Calculate comprehensive risk radar for a patient"""
        patient_id = patient_data.get("patient_id", "unknown")
        risk_factors = []

        # Calculate individual risk dimensions
        sepsis_risk = self._calc_sepsis_risk(patient_data, risk_factors)
        cardiac_risk = self._calc_cardiac_risk(patient_data, risk_factors)
        fall_risk = self._calc_fall_risk(patient_data, risk_factors)
        readmission_risk = self._calc_readmission_risk(patient_data, risk_factors)
        medication_risk = self._calc_medication_risk(patient_data, risk_factors)
        infection_risk = self._calc_infection_risk(patient_data, risk_factors)
        deterioration_risk = self._calc_deterioration_risk(patient_data, risk_factors)

        # Overall risk is weighted average
        overall = (
            sepsis_risk * 0.2 +
            cardiac_risk * 0.15 +
            fall_risk * 0.1 +
            readmission_risk * 0.1 +
            medication_risk * 0.15 +
            infection_risk * 0.15 +
            deterioration_risk * 0.15
        )

        return RiskRadar(
            patient_id=patient_id,
            sepsis_risk=round(sepsis_risk, 1),
            cardiac_risk=round(cardiac_risk, 1),
            fall_risk=round(fall_risk, 1),
            readmission_risk=round(readmission_risk, 1),
            medication_risk=round(medication_risk, 1),
            infection_risk=round(infection_risk, 1),
            deterioration_risk=round(deterioration_risk, 1),
            overall_risk=round(overall, 1),
            risk_factors=risk_factors,
            last_updated=datetime.utcnow()
        )

    def _calc_sepsis_risk(self, data: dict, factors: List[str]) -> float:
        """Sepsis risk based on vitals and labs"""
        score = 0.0
        vitals = data.get("latest_vitals", {})

        if vitals.get("temperature", 37) > 38.3 or vitals.get("temperature", 37) < 36.0:
            score += 25
            factors.append("Abnormal temperature - sepsis indicator")
        if vitals.get("heart_rate", 75) > 90:
            score += 15
            factors.append("Tachycardia - sepsis indicator")
        if vitals.get("respiratory_rate", 16) > 22:
            score += 20
            factors.append("Tachypnea - sepsis/qSOFA indicator")
        if vitals.get("systolic_bp", 120) < 100:
            score += 25
            factors.append("Hypotension - sepsis/qSOFA indicator")

        # Lab markers
        for lab in data.get("lab_results", []):
            if lab.get("test_name") == "WBC" and (lab.get("value", 7) > 12 or lab.get("value", 7) < 4):
                score += 15
            if lab.get("test_name") == "Lactate" and lab.get("value", 1) > 2:
                score += 20

        return min(score, 100)

    def _calc_cardiac_risk(self, data: dict, factors: List[str]) -> float:
        """Cardiac risk based on vitals and labs"""
        score = 0.0
        vitals = data.get("latest_vitals", {})

        if vitals.get("heart_rate", 75) > 120 or vitals.get("heart_rate", 75) < 50:
            score += 25
            factors.append("Abnormal heart rate - cardiac risk")
        if vitals.get("systolic_bp", 120) > 160:
            score += 20
            factors.append("Hypertension - cardiac risk")

        for lab in data.get("lab_results", []):
            if lab.get("test_name") == "Troponin" and lab.get("value", 0) > 0.04:
                score += 35
                factors.append("Elevated troponin - cardiac risk")
            if lab.get("test_name") == "BNP" and lab.get("value", 0) > 100:
                score += 20
                factors.append("Elevated BNP - heart failure indicator")

        # History factors
        history = data.get("medical_history", [])
        cardiac_conditions = ["MI", "Heart Failure", "Atrial Fibrillation", "CAD", "Arrhythmia"]
        for condition in cardiac_conditions:
            if any(condition.lower() in h.lower() for h in history):
                score += 10

        return min(score, 100)

    def _calc_fall_risk(self, data: dict, factors: List[str]) -> float:
        """Fall risk assessment (simplified Morse Fall Scale)"""
        score = 0.0
        patient = data

        # Age factor
        dob = patient.get("date_of_birth")
        if dob:
            try:
                from datetime import date
                if isinstance(dob, str):
                    birth = date.fromisoformat(dob)
                else:
                    birth = dob
                age = (date.today() - birth).days // 365
                if age > 65:
                    score += 20
                    factors.append(f"Age {age} - increased fall risk")
                if age > 80:
                    score += 15
            except (ValueError, TypeError):
                pass

        # Medication factors
        fall_risk_meds = ["sedative", "opioid", "benzodiazepine", "antihypertensive", "diuretic"]
        for med in data.get("medications", []):
            drug = med.get("drug_name", "").lower()
            if any(risk_med in drug for risk_med in fall_risk_meds):
                score += 10
                factors.append(f"Fall-risk medication: {med.get('drug_name')}")

        # Mobility and consciousness
        vitals = data.get("latest_vitals", {})
        if vitals.get("consciousness_level") and vitals["consciousness_level"] != "Alert":
            score += 25
            factors.append("Altered consciousness - fall risk")

        # Orthostatic hypotension risk
        if vitals.get("systolic_bp", 120) < 90:
            score += 15
            factors.append("Hypotension - orthostatic fall risk")

        return min(score, 100)

    def _calc_readmission_risk(self, data: dict, factors: List[str]) -> float:
        """30-day readmission risk"""
        score = 0.0

        # Multiple diagnoses
        diagnoses = data.get("diagnoses", [])
        if len(diagnoses) > 3:
            score += 20
            factors.append(f"{len(diagnoses)} active diagnoses - readmission risk")

        # Multiple medications
        active_meds = [m for m in data.get("medications", []) if m.get("status") == "active"]
        if len(active_meds) > 5:
            score += 15
            factors.append(f"Polypharmacy ({len(active_meds)} medications)")

        # Chronic conditions
        history = data.get("medical_history", [])
        chronic_conditions = ["diabetes", "COPD", "heart failure", "CKD", "cirrhosis"]
        for condition in chronic_conditions:
            if any(condition.lower() in h.lower() for h in history):
                score += 10

        return min(score, 100)

    def _calc_medication_risk(self, data: dict, factors: List[str]) -> float:
        """Medication safety risk"""
        score = 0.0
        medications = data.get("medications", [])
        allergies = data.get("allergies", [])

        # Polypharmacy
        active_meds = [m for m in medications if m.get("status") == "active"]
        if len(active_meds) > 8:
            score += 30
            factors.append("High polypharmacy risk")
        elif len(active_meds) > 5:
            score += 15

        # High-risk medications
        high_risk = ["warfarin", "insulin", "heparin", "digoxin", "methotrexate", "opioid"]
        for med in active_meds:
            if any(hr in med.get("drug_name", "").lower() for hr in high_risk):
                score += 15
                factors.append(f"High-risk medication: {med.get('drug_name')}")

        # Allergy count
        if len(allergies) > 3:
            score += 10

        return min(score, 100)

    def _calc_infection_risk(self, data: dict, factors: List[str]) -> float:
        """Infection risk assessment"""
        score = 0.0
        vitals = data.get("latest_vitals", {})

        if vitals.get("temperature", 37) > 38.0:
            score += 25
            factors.append("Fever - infection indicator")

        for lab in data.get("lab_results", []):
            if lab.get("test_name") == "WBC" and lab.get("value", 7) > 11:
                score += 20
                factors.append("Elevated WBC - infection indicator")
            if lab.get("test_name") == "CRP" and lab.get("value", 0) > 10:
                score += 15
            if lab.get("test_name") == "Procalcitonin" and lab.get("value", 0) > 0.1:
                score += 20

        return min(score, 100)

    def _calc_deterioration_risk(self, data: dict, factors: List[str]) -> float:
        """Clinical deterioration risk (NEWS-like scoring)"""
        score = 0.0
        vitals = data.get("latest_vitals", {})

        # Oxygen saturation
        spo2 = vitals.get("oxygen_saturation", 98)
        if spo2 < 92:
            score += 30
        elif spo2 < 94:
            score += 15

        # Respiratory rate
        rr = vitals.get("respiratory_rate", 16)
        if rr < 9 or rr > 25:
            score += 25
        elif rr < 12 or rr > 20:
            score += 10

        # Systolic BP
        sbp = vitals.get("systolic_bp", 120)
        if sbp < 90 or sbp > 200:
            score += 25
        elif sbp < 100 or sbp > 160:
            score += 10

        # Consciousness
        if vitals.get("consciousness_level") and vitals["consciousness_level"] != "Alert":
            score += 25
            factors.append("Altered consciousness - deterioration risk")

        return min(score, 100)
