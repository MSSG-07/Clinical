"""
Clinical Guardian - Medication Safety Rules
Checks drug interactions and allergy contraindications.
"""
from typing import List, Dict, Any
from app.models.alert import AlertCreate, AlertSeverity, AlertCategory
from app.models.recommendation import RecommendationCreate, RecommendationPriority, RecommendationCategory
from app.models.medication import DRUG_INTERACTIONS_DB, DrugInteractionSeverity
import logging

logger = logging.getLogger(__name__)


# Drug class mappings for interaction checking
DRUG_CLASSES = {
    "Lisinopril": ["ACE Inhibitor"],
    "Enalapril": ["ACE Inhibitor"],
    "Ramipril": ["ACE Inhibitor"],
    "Captopril": ["ACE Inhibitor"],
    "Fluoxetine": ["SSRI"],
    "Sertraline": ["SSRI"],
    "Paroxetine": ["SSRI"],
    "Escitalopram": ["SSRI"],
    "Citalopram": ["SSRI"],
    "Phenelzine": ["MAO Inhibitor"],
    "Tranylcypromine": ["MAO Inhibitor"],
    "Selegiline": ["MAO Inhibitor"],
    "Metoprolol": ["Beta Blocker"],
    "Atenolol": ["Beta Blocker"],
    "Propranolol": ["Beta Blocker"],
    "Carvedilol": ["Beta Blocker"],
    "Ibuprofen": ["NSAIDs"],
    "Naproxen": ["NSAIDs"],
    "Diclofenac": ["NSAIDs"],
    "Celecoxib": ["NSAIDs"],
    "Indomethacin": ["NSAIDs"],
    "Atorvastatin": ["Statin"],
    "Rosuvastatin": ["Statin"],
    "Pravastatin": ["Statin"],
    "Lovastatin": ["Statin"],
}

# Common allergen cross-reactivity groups
ALLERGEN_CROSS_REACTIVITY = {
    "Penicillin": ["Amoxicillin", "Ampicillin", "Piperacillin", "Cephalosporins"],
    "Sulfa": ["Sulfamethoxazole", "Sulfasalazine", "Celecoxib", "Dapsone"],
    "Aspirin": ["Ibuprofen", "Naproxen", "Diclofenac", "Ketorolac"],
    "Codeine": ["Morphine", "Hydrocodone", "Oxycodone"],
}


class MedicationSafetyRules:
    """Drug interaction and allergy checking rule engine"""

    def check_safety(
        self, drug_name: str, patient_id: str,
        current_medications: List[dict], allergies: List[dict]
    ) -> Dict[str, Any]:
        """
        Comprehensive medication safety check:
        1. Drug-drug interactions
        2. Drug-allergy contraindications
        3. Drug class contraindications
        """
        results = {
            "is_safe": True,
            "alerts": [],
            "recommendations": [],
            "interactions": [],
            "allergy_warnings": [],
        }

        # Check drug interactions
        interactions = self._check_interactions(drug_name, patient_id, current_medications)
        results["interactions"] = interactions
        for interaction in interactions:
            severity = interaction["severity"]
            if severity in [DrugInteractionSeverity.MAJOR, DrugInteractionSeverity.CONTRAINDICATED]:
                results["is_safe"] = False
                alert_severity = AlertSeverity.EMERGENCY if severity == DrugInteractionSeverity.CONTRAINDICATED \
                    else AlertSeverity.CRITICAL
                alert = AlertCreate(
                    patient_id=patient_id,
                    title=f"💊 Drug Interaction: {drug_name} + {interaction['interacting_drug']}",
                    message=interaction["description"],
                    severity=alert_severity,
                    category=AlertCategory.DRUG_INTERACTION,
                    source="medication_safety_engine",
                    indicators=[
                        f"Drug A: {drug_name}",
                        f"Drug B: {interaction['interacting_drug']}",
                        f"Severity: {severity.value}",
                        f"Effect: {interaction['clinical_effect']}",
                    ],
                    evidence=f"Drug interaction database - Severity: {severity.value}",
                    recommended_action=interaction["recommendation"],
                    related_data=interaction
                )
                results["alerts"].append(alert)

                rec = RecommendationCreate(
                    patient_id=patient_id,
                    title=f"Review {drug_name} Prescription",
                    description=f"Drug interaction detected between {drug_name} and {interaction['interacting_drug']}. "
                                f"{interaction['recommendation']}",
                    priority=RecommendationPriority.URGENT if severity == DrugInteractionSeverity.CONTRAINDICATED
                    else RecommendationPriority.HIGH,
                    category=RecommendationCategory.MEDICATION,
                    rationale=interaction["clinical_effect"],
                    suggested_actions=[interaction["recommendation"]],
                    contraindications=[f"Concurrent use with {interaction['interacting_drug']}"]
                )
                results["recommendations"].append(rec)

            elif severity == DrugInteractionSeverity.MODERATE:
                alert = AlertCreate(
                    patient_id=patient_id,
                    title=f"⚠️ Moderate Interaction: {drug_name} + {interaction['interacting_drug']}",
                    message=interaction["description"],
                    severity=AlertSeverity.WARNING,
                    category=AlertCategory.DRUG_INTERACTION,
                    source="medication_safety_engine",
                    indicators=[
                        f"Drug A: {drug_name}",
                        f"Drug B: {interaction['interacting_drug']}",
                        f"Severity: moderate",
                    ],
                    recommended_action=interaction["recommendation"],
                    related_data=interaction
                )
                results["alerts"].append(alert)

        # Check allergies
        allergy_warnings = self._check_allergies(drug_name, patient_id, allergies)
        results["allergy_warnings"] = allergy_warnings
        for warning in allergy_warnings:
            results["is_safe"] = False
            alert = AlertCreate(
                patient_id=patient_id,
                title=f"🚫 Allergy Alert: {drug_name}",
                message=f"Patient has documented allergy to {warning['allergen']}. "
                        f"{drug_name} may cause {warning.get('reaction', 'allergic reaction')}.",
                severity=AlertSeverity.EMERGENCY,
                category=AlertCategory.ALLERGY,
                source="medication_safety_engine",
                indicators=[
                    f"Allergen: {warning['allergen']}",
                    f"Reaction: {warning.get('reaction', 'unknown')}",
                    f"Cross-reactivity: {warning.get('cross_reactive', False)}",
                ],
                recommended_action=f"DO NOT administer {drug_name}. "
                                   f"Consider alternative medication without cross-reactivity.",
                related_data=warning
            )
            results["alerts"].append(alert)

        return results

    def _check_interactions(self, drug_name: str, patient_id: str, current_medications: List[dict]) -> List[dict]:
        """Check for drug-drug interactions"""
        interactions = []
        drug_classes = DRUG_CLASSES.get(drug_name, [drug_name])

        for med in current_medications:
            other_drug = med.get("drug_name", "")
            if other_drug == drug_name:
                continue

            other_classes = DRUG_CLASSES.get(other_drug, [other_drug])

            # Check direct and class-based interactions
            for db_interaction in DRUG_INTERACTIONS_DB:
                check_pairs = []
                for dc in drug_classes + [drug_name]:
                    for oc in other_classes + [other_drug]:
                        check_pairs.append((dc, oc))

                for pair in check_pairs:
                    if (pair[0] == db_interaction.drug_a and pair[1] == db_interaction.drug_b) or \
                       (pair[0] == db_interaction.drug_b and pair[1] == db_interaction.drug_a):
                        interactions.append({
                            "drug": drug_name,
                            "interacting_drug": other_drug,
                            "severity": db_interaction.severity,
                            "description": db_interaction.description,
                            "clinical_effect": db_interaction.clinical_effect,
                            "recommendation": db_interaction.recommendation,
                        })
                        break

        return interactions

    def _check_allergies(self, drug_name: str, patient_id: str, allergies: List[dict]) -> List[dict]:
        """Check for allergy contraindications including cross-reactivity"""
        warnings = []

        for allergy in allergies:
            allergen = allergy.get("allergen", "")

            # Direct match
            if drug_name.lower() == allergen.lower():
                warnings.append({
                    "allergen": allergen,
                    "reaction": allergy.get("reaction", "unknown"),
                    "severity": allergy.get("severity", "moderate"),
                    "cross_reactive": False,
                    "match_type": "direct"
                })
                continue

            # Cross-reactivity check
            for group_allergen, cross_drugs in ALLERGEN_CROSS_REACTIVITY.items():
                if allergen.lower() == group_allergen.lower():
                    if drug_name in cross_drugs:
                        warnings.append({
                            "allergen": allergen,
                            "reaction": allergy.get("reaction", "unknown"),
                            "severity": allergy.get("severity", "moderate"),
                            "cross_reactive": True,
                            "cross_reactive_group": group_allergen,
                            "match_type": "cross_reactivity"
                        })

        return warnings
