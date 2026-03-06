"""
Clinical Guardian - Lab Result Analysis Rules
Evaluates lab results for clinical significance and trends.
"""
from typing import Dict, Any, List
from app.models.alert import AlertCreate, AlertSeverity, AlertCategory
from app.models.recommendation import RecommendationCreate, RecommendationPriority, RecommendationCategory
from app.models.lab_results import LAB_REFERENCE_RANGES
import logging

logger = logging.getLogger(__name__)


class LabResultRules:
    """Evaluates lab results against reference ranges and clinical significance"""

    # Critical lab value thresholds (panic values requiring immediate notification)
    PANIC_VALUES = {
        "Glucose": {"low": 40, "high": 500},
        "Potassium": {"low": 2.5, "high": 6.5},
        "Sodium": {"low": 120, "high": 160},
        "Calcium": {"low": 6.0, "high": 13.0},
        "Hemoglobin": {"low": 7.0, "high": 20.0},
        "Platelets": {"low": 50, "high": 1000},
        "INR": {"low": None, "high": 5.0},
        "Troponin": {"low": None, "high": 0.4},
        "Lactate": {"low": None, "high": 4.0},
        "Creatinine": {"low": None, "high": 10.0},
        "WBC": {"low": 2.0, "high": 30.0},
    }

    def evaluate(self, lab_results: List[dict], patient_id: str) -> Dict[str, Any]:
        """Evaluate lab results for abnormalities"""
        results = {
            "alerts": [],
            "recommendations": [],
            "abnormal_results": [],
            "critical_results": [],
        }

        for lab in lab_results:
            test_name = lab.get("test_name", "")
            value = lab.get("value", 0)
            ref_range = LAB_REFERENCE_RANGES.get(test_name, {})

            if not ref_range:
                continue

            ref_low = lab.get("reference_range_low", ref_range.get("low"))
            ref_high = lab.get("reference_range_high", ref_range.get("high"))
            unit = ref_range.get("unit", "")

            # Check for panic/critical values first
            panic = self.PANIC_VALUES.get(test_name)
            if panic:
                is_panic = False
                direction = ""
                if panic.get("low") is not None and value <= panic["low"]:
                    is_panic = True
                    direction = "critically low"
                elif panic.get("high") is not None and value >= panic["high"]:
                    is_panic = True
                    direction = "critically high"

                if is_panic:
                    results["critical_results"].append({
                        "test": test_name, "value": value, "direction": direction
                    })
                    alert = AlertCreate(
                        patient_id=patient_id,
                        title=f"🚨 Critical Lab: {test_name}",
                        message=f"PANIC VALUE: {test_name} is {direction}: {value} {unit} "
                                f"(Panic range: {panic.get('low', 'N/A')}-{panic.get('high', 'N/A')} {unit})",
                        severity=AlertSeverity.EMERGENCY,
                        category=AlertCategory.LAB_RESULT,
                        source="lab_analysis_engine",
                        indicators=[
                            f"{test_name}: {value} {unit}",
                            f"Panic value threshold breached",
                            f"Direction: {direction}"
                        ],
                        evidence="Critical/Panic lab value per clinical laboratory standards",
                        recommended_action=self._get_critical_lab_action(test_name, value, direction),
                        related_data={"test": test_name, "value": value, "panic_range": panic}
                    )
                    results["alerts"].append(alert)
                    continue

            # Check against normal reference ranges
            if ref_low is not None and value < ref_low:
                results["abnormal_results"].append({
                    "test": test_name, "value": value, "direction": "low"
                })
                alert = AlertCreate(
                    patient_id=patient_id,
                    title=f"📉 Low {test_name}",
                    message=f"{test_name} below reference range: {value} {unit} "
                            f"(Normal: {ref_low}-{ref_high} {unit})",
                    severity=AlertSeverity.WARNING,
                    category=AlertCategory.LAB_RESULT,
                    source="lab_analysis_engine",
                    indicators=[f"{test_name}: {value} {unit}", "Below reference range"],
                    recommended_action=self._get_abnormal_lab_action(test_name, "low"),
                    related_data={"test": test_name, "value": value, "ref_range": {"low": ref_low, "high": ref_high}}
                )
                results["alerts"].append(alert)

            elif ref_high is not None and value > ref_high:
                results["abnormal_results"].append({
                    "test": test_name, "value": value, "direction": "high"
                })
                alert = AlertCreate(
                    patient_id=patient_id,
                    title=f"📈 Elevated {test_name}",
                    message=f"{test_name} above reference range: {value} {unit} "
                            f"(Normal: {ref_low}-{ref_high} {unit})",
                    severity=AlertSeverity.WARNING,
                    category=AlertCategory.LAB_RESULT,
                    source="lab_analysis_engine",
                    indicators=[f"{test_name}: {value} {unit}", "Above reference range"],
                    recommended_action=self._get_abnormal_lab_action(test_name, "high"),
                    related_data={"test": test_name, "value": value, "ref_range": {"low": ref_low, "high": ref_high}}
                )
                results["alerts"].append(alert)

        # Generate consolidated recommendations
        if results["critical_results"]:
            rec = RecommendationCreate(
                patient_id=patient_id,
                title="Urgent Lab Review Required",
                description=f"{len(results['critical_results'])} critical lab value(s) detected requiring immediate review.",
                priority=RecommendationPriority.URGENT,
                category=RecommendationCategory.DIAGNOSTIC,
                rationale="Critical/panic lab values detected",
                suggested_actions=[
                    "Verify results - consider repeat testing",
                    "Correlate with clinical presentation",
                    "Initiate appropriate treatment protocols",
                    "Notify attending physician immediately",
                ]
            )
            results["recommendations"].append(rec)

        return results

    def _get_critical_lab_action(self, test: str, value: float, direction: str) -> str:
        actions = {
            "Glucose": f"{'STAT: Administer D50W IV. Recheck in 15 min.' if 'low' in direction else 'Insulin protocol. Check ketones. Rule out DKA.'}",
            "Potassium": f"{'STAT: IV potassium replacement with cardiac monitoring.' if 'low' in direction else 'STAT: Calcium gluconate IV, insulin+D50, kayexalate. Cardiac monitoring. Nephrology consult.'}",
            "Sodium": f"{'Correct slowly (≤10 mEq/L/24hr) to avoid osmotic demyelination.' if 'low' in direction else 'Assess volume status. Free water replacement.'}",
            "Hemoglobin": f"{'Type and crossmatch. Consider transfusion. Evaluate for active bleeding.' if 'low' in direction else 'Evaluate for polycythemia. Consider phlebotomy.'}",
            "Platelets": f"{'Risk of spontaneous bleeding. Consider platelet transfusion. Hematology consult.' if 'low' in direction else 'Evaluate for reactive vs clonal thrombocytosis.'}",
            "Troponin": "Cardiology consult. 12-lead ECG. Evaluate for ACS. Consider cardiac catheterization.",
            "Lactate": "Evaluate for tissue hypoperfusion. Aggressive fluid resuscitation. Assess for sepsis, hemorrhage, or cardiogenic shock.",
            "INR": "Hold anticoagulation. Consider Vitamin K or FFP if active bleeding.",
        }
        return actions.get(test, "Immediate physician notification. Repeat test to confirm. Correlate clinically.")

    def _get_abnormal_lab_action(self, test: str, direction: str) -> str:
        actions = {
            "WBC": f"{'Evaluate for bone marrow suppression, viral infection, or medication effect.' if direction == 'low' else 'Evaluate for infection, inflammation, or leukemia.'}",
            "Hemoglobin": f"{'Evaluate for anemia cause: iron studies, B12, folate.' if direction == 'low' else 'Monitor. Consider hematology referral.'}",
            "Creatinine": f"{'Usually not clinically significant alone.' if direction == 'low' else 'Evaluate renal function. Calculate GFR. Assess medications.'}",
            "ALT": f"{'Monitor.' if direction == 'low' else 'Evaluate for hepatic causes. Check other liver enzymes.'}",
            "AST": f"{'Monitor.' if direction == 'low' else 'Evaluate for hepatic or cardiac causes.'}",
            "TSH": f"{'Evaluate for hyperthyroidism. Check free T4.' if direction == 'low' else 'Evaluate for hypothyroidism. Check free T4.'}",
        }
        return actions.get(test, f"Monitor trend. Correlate with clinical picture. Consider repeat testing.")
