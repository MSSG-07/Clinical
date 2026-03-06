"""
Clinical Guardian - Data Format Converter
Standardizes various input formats into the internal CDSS format.
"""
from typing import Dict, Any, List, Optional
from datetime import datetime
from adapters.hl7_fhir.fhir_converter import fhir_converter
from adapters.hl7_fhir.hl7_parser import hl7_parser
import logging

logger = logging.getLogger(__name__)


class DataConverter:
    """
    Unified adapter that accepts data from multiple sources
    and converts to Clinical Guardian's internal format.
    """

    def __init__(self):
        self.fhir = fhir_converter
        self.hl7 = hl7_parser

    def convert_from_fhir_bundle(self, bundle: dict) -> Dict[str, Any]:
        """
        Process a FHIR Bundle containing multiple resources.
        Extracts and converts Patient, Observations, MedicationRequests, AllergyIntolerances.
        """
        result = {
            "patients": [],
            "vitals": [],
            "lab_results": [],
            "medications": [],
            "allergies": [],
            "errors": [],
        }

        entries = bundle.get("entry", [])
        current_patient_id = None

        for entry in entries:
            resource = entry.get("resource", {})
            resource_type = resource.get("resourceType", "")

            try:
                if resource_type == "Patient":
                    patient = self.fhir.convert_patient(resource)
                    current_patient_id = patient["patient_id"]
                    result["patients"].append(patient)

                elif resource_type == "Observation":
                    pid = self._extract_patient_reference(resource) or current_patient_id
                    if pid:
                        category = self._get_observation_category(resource)
                        if category == "vital-signs":
                            vitals = self.fhir.convert_observation_to_vitals(resource, pid)
                            result["vitals"].append(vitals)
                        else:
                            lab = self.fhir.convert_observation_to_lab(resource, pid)
                            result["lab_results"].append(lab)

                elif resource_type == "MedicationRequest":
                    pid = self._extract_patient_reference(resource) or current_patient_id
                    if pid:
                        med = self.fhir.convert_medication_request(resource, pid)
                        result["medications"].append(med)

                elif resource_type == "AllergyIntolerance":
                    pid = self._extract_patient_reference(resource) or current_patient_id
                    if pid:
                        allergy = self.fhir.convert_allergy(resource, pid)
                        result["allergies"].append({"patient_id": pid, **allergy})

            except Exception as e:
                result["errors"].append({
                    "resource_type": resource_type,
                    "resource_id": resource.get("id", "unknown"),
                    "error": str(e)
                })

        logger.info(
            f"🔄 FHIR Bundle converted: {len(result['patients'])} patients, "
            f"{len(result['vitals'])} vitals, {len(result['lab_results'])} labs, "
            f"{len(result['medications'])} meds"
        )
        return result

    def convert_from_hl7(self, raw_message: str) -> Dict[str, Any]:
        """Convert HL7 v2.x message to internal format"""
        return self.hl7.parse_message(raw_message)

    def _extract_patient_reference(self, resource: dict) -> Optional[str]:
        """Extract patient ID from FHIR resource subject reference"""
        subject = resource.get("subject", resource.get("patient", {}))
        ref = subject.get("reference", "")
        if ref.startswith("Patient/"):
            return ref.replace("Patient/", "")
        return subject.get("display") or ref or None

    def _get_observation_category(self, observation: dict) -> str:
        """Determine observation category (vital-signs vs laboratory)"""
        categories = observation.get("category", [])
        for cat in categories:
            codings = cat.get("coding", [])
            for coding in codings:
                if coding.get("code") == "vital-signs":
                    return "vital-signs"
                if coding.get("code") == "laboratory":
                    return "laboratory"
        return "laboratory"  # default


# Singleton
data_converter = DataConverter()
