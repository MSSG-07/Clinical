"""
Clinical Guardian - Vital Sign Clinical Rules
Evaluates vital signs against medical guidelines to detect abnormalities.
"""
from typing import List, Tuple
from app.models.alert import AlertCreate, AlertSeverity, AlertCategory
from app.models.vitals import VitalSign


class VitalSignRules:
    """
    Rules for evaluating vital signs based on clinical guidelines.
    Each rule checks a specific vital parameter and generates alerts.
    """

    # Critical thresholds (immediate danger)
    CRITICAL_THRESHOLDS = {
        "heart_rate": {"low": 40, "high": 150},
        "systolic_bp": {"low": 70, "high": 200},
        "diastolic_bp": {"low": 40, "high": 130},
        "temperature": {"low": 34.0, "high": 40.0},
        "respiratory_rate": {"low": 8, "high": 35},
        "oxygen_saturation": {"low": 88, "high": 100},
        "blood_glucose": {"low": 50, "high": 400},
    }

    # Warning thresholds (needs attention)
    WARNING_THRESHOLDS = {
        "heart_rate": {"low": 50, "high": 120},
        "systolic_bp": {"low": 85, "high": 160},
        "diastolic_bp": {"low": 50, "high": 100},
        "temperature": {"low": 35.5, "high": 38.5},
        "respiratory_rate": {"low": 10, "high": 25},
        "oxygen_saturation": {"low": 92, "high": 100},
        "blood_glucose": {"low": 60, "high": 200},
    }

    VITAL_NAMES = {
        "heart_rate": "Heart Rate",
        "systolic_bp": "Systolic Blood Pressure",
        "diastolic_bp": "Diastolic Blood Pressure",
        "temperature": "Body Temperature",
        "respiratory_rate": "Respiratory Rate",
        "oxygen_saturation": "Oxygen Saturation (SpO2)",
        "blood_glucose": "Blood Glucose",
    }

    VITAL_UNITS = {
        "heart_rate": "bpm",
        "systolic_bp": "mmHg",
        "diastolic_bp": "mmHg",
        "temperature": "°C",
        "respiratory_rate": "breaths/min",
        "oxygen_saturation": "%",
        "blood_glucose": "mg/dL",
    }

    def evaluate(self, vitals: VitalSign) -> Tuple[List[AlertCreate], List[str]]:
        """Evaluate all vital signs and return alerts + abnormal flags"""
        alerts = []
        flags = []

        vital_checks = {
            "heart_rate": vitals.heart_rate,
            "systolic_bp": vitals.systolic_bp,
            "diastolic_bp": vitals.diastolic_bp,
            "temperature": vitals.temperature,
            "respiratory_rate": vitals.respiratory_rate,
            "oxygen_saturation": vitals.oxygen_saturation,
            "blood_glucose": vitals.blood_glucose,
        }

        for vital_key, value in vital_checks.items():
            if value is None:
                continue

            vital_name = self.VITAL_NAMES[vital_key]
            unit = self.VITAL_UNITS[vital_key]

            # Check critical thresholds
            crit = self.CRITICAL_THRESHOLDS[vital_key]
            if value < crit["low"] or value > crit["high"]:
                direction = "critically low" if value < crit["low"] else "critically high"
                alert = AlertCreate(
                    patient_id=vitals.patient_id,
                    title=f"🚨 Critical {vital_name}",
                    message=f"{vital_name} is {direction}: {value} {unit} "
                            f"(Critical range: {crit['low']}-{crit['high']} {unit})",
                    severity=AlertSeverity.EMERGENCY,
                    category=AlertCategory.VITAL_SIGN,
                    source="vital_sign_rule_engine",
                    indicators=[f"{vital_name}: {value} {unit}", f"Critical threshold breached"],
                    evidence="Based on standard clinical vital sign monitoring guidelines",
                    recommended_action=self._get_critical_action(vital_key, value, direction),
                    related_data={"vital": vital_key, "value": value, "threshold": crit}
                )
                alerts.append(alert)
                flags.append(f"{vital_key}_critical_{direction.replace(' ', '_')}")
                continue

            # Check warning thresholds
            warn = self.WARNING_THRESHOLDS[vital_key]
            if value < warn["low"] or value > warn["high"]:
                direction = "low" if value < warn["low"] else "high"
                alert = AlertCreate(
                    patient_id=vitals.patient_id,
                    title=f"⚠️ Abnormal {vital_name}",
                    message=f"{vital_name} is {direction}: {value} {unit} "
                            f"(Normal range: {warn['low']}-{warn['high']} {unit})",
                    severity=AlertSeverity.WARNING,
                    category=AlertCategory.VITAL_SIGN,
                    source="vital_sign_rule_engine",
                    indicators=[f"{vital_name}: {value} {unit}", f"Outside normal range"],
                    evidence="Based on standard clinical vital sign reference ranges",
                    recommended_action=self._get_warning_action(vital_key, value, direction),
                    related_data={"vital": vital_key, "value": value, "threshold": warn}
                )
                alerts.append(alert)
                flags.append(f"{vital_key}_{direction}")

        # Check consciousness level
        if vitals.consciousness_level and vitals.consciousness_level.upper() != "ALERT":
            severity = AlertSeverity.EMERGENCY if vitals.consciousness_level.upper() in ["PAIN", "UNRESPONSIVE"] \
                else AlertSeverity.WARNING
            alert = AlertCreate(
                patient_id=vitals.patient_id,
                title="🧠 Altered Consciousness Level",
                message=f"Patient consciousness level: {vitals.consciousness_level} (AVPU scale)",
                severity=severity,
                category=AlertCategory.DETERIORATION,
                source="vital_sign_rule_engine",
                indicators=[f"AVPU: {vitals.consciousness_level}"],
                evidence="AVPU scale assessment per emergency clinical guidelines",
                recommended_action="Immediate neurological assessment. Consider GCS evaluation. "
                                   "Evaluate for potential causes: hypoglycemia, stroke, medication effects."
            )
            alerts.append(alert)

        # Check pain level
        if vitals.pain_level is not None and vitals.pain_level >= 7:
            alert = AlertCreate(
                patient_id=vitals.patient_id,
                title="😣 Severe Pain Reported",
                message=f"Patient reports pain level {vitals.pain_level}/10",
                severity=AlertSeverity.WARNING,
                category=AlertCategory.VITAL_SIGN,
                source="vital_sign_rule_engine",
                indicators=[f"Pain level: {vitals.pain_level}/10"],
                recommended_action="Reassess pain management plan. Consider analgesic dose adjustment."
            )
            alerts.append(alert)

        return alerts, flags

    def _get_critical_action(self, vital: str, value: float, direction: str) -> str:
        actions = {
            "heart_rate": f"Immediate cardiac assessment. {'Consider atropine for severe bradycardia.' if 'low' in direction else 'Consider rate control. Rule out SVT/VT.'}",
            "systolic_bp": f"{'Stat IV fluid bolus. Consider vasopressors. Rule out hemorrhage/septic shock.' if 'low' in direction else 'Administer IV antihypertensive. Rule out hypertensive emergency.'}",
            "diastolic_bp": f"{'Evaluate for shock. Check perfusion status.' if 'low' in direction else 'Assess for end-organ damage. Consider IV labetalol.'}",
            "temperature": f"{'Active rewarming. Check for hypothermia causes.' if 'low' in direction else 'Blood cultures, start empiric antibiotics. Consider cooling measures.'}",
            "respiratory_rate": f"{'Assess airway. Prepare for intubation if needed.' if 'low' in direction else 'Assess for respiratory distress. Consider ABG, chest X-ray.'}",
            "oxygen_saturation": "Apply supplemental O2. Consider ABG. Assess for respiratory failure. Prepare for possible intubation.",
            "blood_glucose": f"{'Stat D50W 25mL IV push. Recheck glucose in 15 minutes.' if 'low' in direction else 'Insulin protocol. Check ketones. Rule out DKA/HHS.'}",
        }
        return actions.get(vital, "Immediate clinical assessment required.")

    def _get_warning_action(self, vital: str, value: float, direction: str) -> str:
        actions = {
            "heart_rate": f"Monitor closely. {'Evaluate medications causing bradycardia.' if direction == 'low' else 'Assess for pain, anxiety, fever, dehydration.'}",
            "systolic_bp": f"{'IV fluid assessment. Monitor urine output.' if direction == 'low' else 'Reassess antihypertensive regimen.'}",
            "diastolic_bp": f"{'Check for orthostatic changes.' if direction == 'low' else 'Monitor for headache, visual changes.'}",
            "temperature": f"{'Monitor for hypothermia progression.' if direction == 'low' else 'Evaluate for infection source. Consider blood cultures.'}",
            "respiratory_rate": f"{'Monitor respiratory effort and SpO2.' if direction == 'low' else 'Assess for dyspnea, anxiety, metabolic acidosis.'}",
            "oxygen_saturation": "Titrate supplemental oxygen. Reassess in 30 minutes.",
            "blood_glucose": f"{'Provide glucose-containing snack/IV dextrose.' if direction == 'low' else 'Review insulin/oral hypoglycemic dosing.'}",
        }
        return actions.get(vital, "Increase monitoring frequency. Clinical review recommended.")
