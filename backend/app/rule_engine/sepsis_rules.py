"""
Clinical Guardian - Sepsis Early Detection Rules
Based on qSOFA, SIRS criteria, and Sepsis-3 definitions
"""
from typing import Dict, Any, List
from app.models.alert import AlertCreate, AlertSeverity, AlertCategory
from app.models.recommendation import RecommendationCreate, RecommendationPriority, RecommendationCategory
from app.models.vitals import VitalSign
import logging

logger = logging.getLogger(__name__)


class SepsisDetectionRules:
    """
    Sepsis detection based on:
    - qSOFA (Quick Sequential Organ Failure Assessment)
    - SIRS (Systemic Inflammatory Response Syndrome) criteria
    - Additional clinical indicators (lactate, WBC, procalcitonin)
    """

    # qSOFA Criteria (≥2 = high risk)
    QSOFA_THRESHOLDS = {
        "respiratory_rate": 22,      # ≥ 22 breaths/min
        "systolic_bp": 100,          # ≤ 100 mmHg
        "consciousness": ["Voice", "Pain", "Unresponsive"],  # Altered mental status
    }

    # SIRS Criteria (≥2 = SIRS positive)
    SIRS_THRESHOLDS = {
        "temperature_high": 38.3,    # > 38.3°C
        "temperature_low": 36.0,     # < 36.0°C
        "heart_rate": 90,            # > 90 bpm
        "respiratory_rate": 20,      # > 20 breaths/min
        "wbc_high": 12.0,           # > 12.0 x10^9/L
        "wbc_low": 4.0,            # < 4.0 x10^9/L
    }

    # Sepsis biomarker thresholds
    BIOMARKER_THRESHOLDS = {
        "lactate_warning": 2.0,      # mmol/L
        "lactate_critical": 4.0,     # mmol/L
        "procalcitonin_warning": 0.5,
        "procalcitonin_critical": 2.0,
        "crp_elevated": 50.0,       # mg/L
    }

    def evaluate(self, vitals: VitalSign, patient_data: dict) -> Dict[str, Any]:
        """
        Evaluate patient for sepsis risk.
        Returns risk score, alerts, and recommendations.
        """
        result = {
            "risk_score": 0.0,
            "qsofa_score": 0,
            "sirs_score": 0,
            "alerts": [],
            "recommendations": [],
            "risk_factors": [],
        }

        # Calculate qSOFA score
        qsofa = self._calculate_qsofa(vitals)
        result["qsofa_score"] = qsofa["score"]
        result["risk_factors"].extend(qsofa["factors"])

        # Calculate SIRS score
        sirs = self._calculate_sirs(vitals, patient_data)
        result["sirs_score"] = sirs["score"]
        result["risk_factors"].extend(sirs["factors"])

        # Check biomarkers
        biomarker_risk = self._check_biomarkers(patient_data)
        result["risk_factors"].extend(biomarker_risk["factors"])

        # Calculate composite risk score (0-100)
        result["risk_score"] = self._calculate_composite_risk(
            qsofa["score"], sirs["score"], biomarker_risk["level"]
        )

        # Generate alerts based on risk level
        if result["risk_score"] >= 75:
            # High sepsis risk
            alert = AlertCreate(
                patient_id=vitals.patient_id,
                title="🔴 HIGH Sepsis Risk Detected",
                message=f"Patient shows high sepsis risk. qSOFA: {qsofa['score']}/3, "
                        f"SIRS: {sirs['score']}/4. Risk Score: {result['risk_score']:.0f}%",
                severity=AlertSeverity.EMERGENCY,
                category=AlertCategory.SEPSIS_RISK,
                source="sepsis_detection_engine",
                indicators=result["risk_factors"],
                evidence="Based on Sepsis-3 definition, qSOFA criteria, and SIRS criteria. "
                         "Singer M et al. JAMA 2016;315(8):801-810",
                recommended_action="IMMEDIATE: Initiate Sepsis Bundle (Hour-1). "
                                   "1) Obtain blood cultures before antibiotics. "
                                   "2) Administer broad-spectrum antibiotics within 1 hour. "
                                   "3) Begin rapid IV crystalloid (30mL/kg) for hypotension or lactate ≥4. "
                                   "4) Measure lactate level. "
                                   "5) Reassess volume status and tissue perfusion.",
                related_data={
                    "qsofa_score": qsofa["score"],
                    "sirs_score": sirs["score"],
                    "risk_score": result["risk_score"]
                }
            )
            result["alerts"].append(alert)

            rec = RecommendationCreate(
                patient_id=vitals.patient_id,
                title="Initiate Sepsis Protocol",
                description="High sepsis risk detected. Immediate intervention recommended per Surviving Sepsis Campaign guidelines.",
                priority=RecommendationPriority.URGENT,
                category=RecommendationCategory.PROCEDURE,
                rationale=f"qSOFA ≥2 ({qsofa['score']}/3) and/or SIRS ≥2 ({sirs['score']}/4) with clinical indicators",
                evidence_source="Surviving Sepsis Campaign: International Guidelines for Management of Sepsis 2021",
                suggested_actions=[
                    "Obtain blood cultures (2 sets) before antibiotics",
                    "Start broad-spectrum IV antibiotics within 1 hour",
                    "Measure serum lactate level",
                    "Begin fluid resuscitation with 30mL/kg crystalloid for hypotension",
                    "Apply vasopressors if MAP < 65 mmHg after fluid resuscitation",
                    "Monitor urine output (target ≥0.5 mL/kg/hr)",
                    "Reassess clinical status every 1-2 hours",
                ]
            )
            result["recommendations"].append(rec)

        elif result["risk_score"] >= 40:
            # Moderate sepsis risk
            alert = AlertCreate(
                patient_id=vitals.patient_id,
                title="🟡 Moderate Sepsis Risk",
                message=f"Patient shows moderate sepsis risk indicators. qSOFA: {qsofa['score']}/3, "
                        f"SIRS: {sirs['score']}/4. Risk Score: {result['risk_score']:.0f}%",
                severity=AlertSeverity.CRITICAL,
                category=AlertCategory.SEPSIS_RISK,
                source="sepsis_detection_engine",
                indicators=result["risk_factors"],
                evidence="Based on screening criteria from Sepsis-3 guidelines",
                recommended_action="Increase monitoring frequency. Obtain blood cultures and lactate level. "
                                   "Consider early antibiotic therapy if infection suspected.",
                related_data={
                    "qsofa_score": qsofa["score"],
                    "sirs_score": sirs["score"],
                    "risk_score": result["risk_score"]
                }
            )
            result["alerts"].append(alert)

            rec = RecommendationCreate(
                patient_id=vitals.patient_id,
                title="Sepsis Screening Recommended",
                description="Moderate sepsis risk indicators present. Further evaluation needed.",
                priority=RecommendationPriority.HIGH,
                category=RecommendationCategory.DIAGNOSTIC,
                rationale=f"Elevated qSOFA ({qsofa['score']}/3) or SIRS ({sirs['score']}/4) criteria",
                suggested_actions=[
                    "Order blood cultures, CBC with differential",
                    "Measure serum lactate, procalcitonin, CRP",
                    "Increase vital sign monitoring to every 1-2 hours",
                    "Assess for potential infection sources",
                    "Consider early empiric antibiotics if infection likely",
                ]
            )
            result["recommendations"].append(rec)

        elif result["risk_score"] >= 20:
            # Low but notable risk
            alert = AlertCreate(
                patient_id=vitals.patient_id,
                title="ℹ️ Sepsis Risk Indicators Present",
                message=f"Some sepsis risk indicators detected. Risk Score: {result['risk_score']:.0f}%",
                severity=AlertSeverity.WARNING,
                category=AlertCategory.SEPSIS_RISK,
                source="sepsis_detection_engine",
                indicators=result["risk_factors"],
                recommended_action="Monitor vital signs closely. Reassess if clinical status changes."
            )
            result["alerts"].append(alert)

        return result

    def _calculate_qsofa(self, vitals: VitalSign) -> Dict[str, Any]:
        """Calculate qSOFA score (0-3)"""
        score = 0
        factors = []

        if vitals.respiratory_rate and vitals.respiratory_rate >= self.QSOFA_THRESHOLDS["respiratory_rate"]:
            score += 1
            factors.append(f"qSOFA: Respiratory rate ≥22 ({vitals.respiratory_rate} breaths/min)")

        if vitals.systolic_bp and vitals.systolic_bp <= self.QSOFA_THRESHOLDS["systolic_bp"]:
            score += 1
            factors.append(f"qSOFA: Systolic BP ≤100 ({vitals.systolic_bp} mmHg)")

        if vitals.consciousness_level and vitals.consciousness_level in self.QSOFA_THRESHOLDS["consciousness"]:
            score += 1
            factors.append(f"qSOFA: Altered mental status ({vitals.consciousness_level})")

        return {"score": score, "factors": factors}

    def _calculate_sirs(self, vitals: VitalSign, patient_data: dict) -> Dict[str, Any]:
        """Calculate SIRS score (0-4)"""
        score = 0
        factors = []

        if vitals.temperature:
            if vitals.temperature > self.SIRS_THRESHOLDS["temperature_high"]:
                score += 1
                factors.append(f"SIRS: Temperature >{self.SIRS_THRESHOLDS['temperature_high']}°C ({vitals.temperature}°C)")
            elif vitals.temperature < self.SIRS_THRESHOLDS["temperature_low"]:
                score += 1
                factors.append(f"SIRS: Temperature <{self.SIRS_THRESHOLDS['temperature_low']}°C ({vitals.temperature}°C)")

        if vitals.heart_rate and vitals.heart_rate > self.SIRS_THRESHOLDS["heart_rate"]:
            score += 1
            factors.append(f"SIRS: Heart rate >90 ({vitals.heart_rate} bpm)")

        if vitals.respiratory_rate and vitals.respiratory_rate > self.SIRS_THRESHOLDS["respiratory_rate"]:
            score += 1
            factors.append(f"SIRS: Respiratory rate >20 ({vitals.respiratory_rate} breaths/min)")

        # Check WBC from lab results
        lab_results = patient_data.get("lab_results", [])
        for lab in lab_results:
            if lab.get("test_name") == "WBC":
                wbc = lab.get("value", 0)
                if wbc > self.SIRS_THRESHOLDS["wbc_high"]:
                    score += 1
                    factors.append(f"SIRS: WBC >{self.SIRS_THRESHOLDS['wbc_high']} ({wbc} x10^9/L)")
                elif wbc < self.SIRS_THRESHOLDS["wbc_low"]:
                    score += 1
                    factors.append(f"SIRS: WBC <{self.SIRS_THRESHOLDS['wbc_low']} ({wbc} x10^9/L)")
                break

        return {"score": score, "factors": factors}

    def _check_biomarkers(self, patient_data: dict) -> Dict[str, Any]:
        """Check sepsis-related biomarkers from lab results"""
        level = "low"
        factors = []

        lab_results = patient_data.get("lab_results", [])
        for lab in lab_results:
            test_name = lab.get("test_name", "")
            value = lab.get("value", 0)

            if test_name == "Lactate":
                if value >= self.BIOMARKER_THRESHOLDS["lactate_critical"]:
                    level = "critical"
                    factors.append(f"Lactate critically elevated: {value} mmol/L (≥4.0)")
                elif value >= self.BIOMARKER_THRESHOLDS["lactate_warning"]:
                    level = "high" if level != "critical" else level
                    factors.append(f"Lactate elevated: {value} mmol/L (≥2.0)")

            elif test_name == "Procalcitonin":
                if value >= self.BIOMARKER_THRESHOLDS["procalcitonin_critical"]:
                    level = "critical" if level != "critical" else level
                    factors.append(f"Procalcitonin critically elevated: {value} ng/mL (≥2.0)")
                elif value >= self.BIOMARKER_THRESHOLDS["procalcitonin_warning"]:
                    level = "high" if level not in ["critical"] else level
                    factors.append(f"Procalcitonin elevated: {value} ng/mL (≥0.5)")

            elif test_name == "CRP":
                if value >= self.BIOMARKER_THRESHOLDS["crp_elevated"]:
                    factors.append(f"CRP elevated: {value} mg/L (≥50)")

        return {"level": level, "factors": factors}

    def _calculate_composite_risk(self, qsofa: int, sirs: int, biomarker_level: str) -> float:
        """Calculate composite sepsis risk score (0-100)"""
        score = 0.0

        # qSOFA contribution (max 40 points)
        score += (qsofa / 3) * 40

        # SIRS contribution (max 30 points)
        score += (sirs / 4) * 30

        # Biomarker contribution (max 30 points)
        biomarker_scores = {"low": 0, "high": 15, "critical": 30}
        score += biomarker_scores.get(biomarker_level, 0)

        return min(score, 100)
