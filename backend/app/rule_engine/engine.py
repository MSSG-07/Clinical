"""
Clinical Guardian - Clinical Rule Engine
Core engine that evaluates patient data against medical rules and guidelines
to detect risks, generate alerts, and provide recommendations.
"""
from typing import List, Optional, Dict, Any
from datetime import datetime
import logging

from app.models.alert import AlertCreate, AlertSeverity, AlertCategory
from app.models.recommendation import RecommendationCreate, RecommendationPriority, RecommendationCategory
from app.models.vitals import VitalSign, VitalRanges
from app.models.workflow import RiskRadar
from app.rule_engine.vital_rules import VitalSignRules
from app.rule_engine.medication_rules import MedicationSafetyRules
from app.rule_engine.sepsis_rules import SepsisDetectionRules
from app.rule_engine.lab_rules import LabResultRules
from app.rule_engine.risk_calculator import RiskCalculator

logger = logging.getLogger(__name__)


class ClinicalRuleEngine:
    """
    Master Clinical Rule Engine
    Orchestrates all sub-rule engines and generates clinical alerts + recommendations.
    """

    def __init__(self):
        self.vital_rules = VitalSignRules()
        self.medication_rules = MedicationSafetyRules()
        self.sepsis_rules = SepsisDetectionRules()
        self.lab_rules = LabResultRules()
        self.risk_calculator = RiskCalculator()
        logger.info("🧠 Clinical Rule Engine initialized")

    async def evaluate_vitals(self, vitals: VitalSign, patient_data: dict = None) -> Dict[str, Any]:
        """
        Evaluate vital signs against clinical rules.
        Returns alerts, recommendations, and abnormal flags.
        """
        results = {
            "alerts": [],
            "recommendations": [],
            "abnormal_flags": [],
            "status": "normal"
        }

        # Run vital sign rules
        vital_alerts, vital_flags = self.vital_rules.evaluate(vitals)
        results["alerts"].extend(vital_alerts)
        results["abnormal_flags"].extend(vital_flags)

        # Check for sepsis risk if patient data available
        if patient_data:
            sepsis_result = self.sepsis_rules.evaluate(vitals, patient_data)
            if sepsis_result["risk_score"] > 0:
                results["alerts"].extend(sepsis_result.get("alerts", []))
                results["recommendations"].extend(sepsis_result.get("recommendations", []))

        # Determine overall status
        if any(a.severity == AlertSeverity.EMERGENCY for a in results["alerts"]):
            results["status"] = "critical"
        elif any(a.severity == AlertSeverity.CRITICAL for a in results["alerts"]):
            results["status"] = "critical"
        elif any(a.severity == AlertSeverity.WARNING for a in results["alerts"]):
            results["status"] = "warning"

        return results

    async def check_medication_safety(
        self, drug_name: str, patient_id: str,
        current_medications: List[dict], allergies: List[dict]
    ) -> Dict[str, Any]:
        """
        Check drug interactions and allergy contraindications before prescribing.
        """
        return self.medication_rules.check_safety(
            drug_name, patient_id, current_medications, allergies
        )

    async def evaluate_lab_results(self, lab_results: List[dict], patient_id: str) -> Dict[str, Any]:
        """Evaluate lab results for abnormalities and clinical significance"""
        return self.lab_rules.evaluate(lab_results, patient_id)

    async def calculate_risk_radar(self, patient_data: dict) -> RiskRadar:
        """Calculate multi-dimensional risk assessment"""
        return self.risk_calculator.calculate(patient_data)

    async def full_patient_evaluation(self, patient_data: dict) -> Dict[str, Any]:
        """
        Comprehensive evaluation of all patient data.
        Called during monitoring cycles.
        """
        patient_id = patient_data.get("patient_id", "unknown")
        results = {
            "patient_id": patient_id,
            "alerts": [],
            "recommendations": [],
            "risk_radar": None,
            "evaluation_time": datetime.utcnow().isoformat()
        }

        # Evaluate latest vitals
        vitals_data = patient_data.get("latest_vitals")
        if vitals_data:
            vitals = VitalSign(**vitals_data)
            vital_results = await self.evaluate_vitals(vitals, patient_data)
            results["alerts"].extend(vital_results["alerts"])
            results["recommendations"].extend(vital_results["recommendations"])

        # Evaluate medications
        medications = patient_data.get("medications", [])
        allergies = patient_data.get("allergies", [])
        for med in medications:
            if med.get("status") == "active":
                med_results = await self.check_medication_safety(
                    med["drug_name"], patient_id, medications, allergies
                )
                results["alerts"].extend(med_results.get("alerts", []))
                results["recommendations"].extend(med_results.get("recommendations", []))

        # Evaluate lab results
        lab_results = patient_data.get("lab_results", [])
        if lab_results:
            lab_eval = await self.evaluate_lab_results(lab_results, patient_id)
            results["alerts"].extend(lab_eval.get("alerts", []))
            results["recommendations"].extend(lab_eval.get("recommendations", []))

        # Calculate risk radar
        results["risk_radar"] = await self.calculate_risk_radar(patient_data)

        logger.info(
            f"📋 Patient {patient_id}: {len(results['alerts'])} alerts, "
            f"{len(results['recommendations'])} recommendations"
        )
        return results


# Singleton instance
rule_engine = ClinicalRuleEngine()
