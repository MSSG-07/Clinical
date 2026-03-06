"""
Clinical Guardian - FHIR Resource Converter
Converts FHIR R4 resources to internal standardized format.
"""
from typing import Dict, Any, Optional, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class FHIRConverter:
    """
    Converts FHIR R4 resources to Clinical Guardian's internal format.
    Supports: Patient, Observation (vitals/labs), MedicationRequest, AllergyIntolerance
    """

    def convert_patient(self, fhir_patient: dict) -> dict:
        """Convert FHIR Patient resource to internal patient format"""
        try:
            # Extract name
            name_data = fhir_patient.get("name", [{}])[0]
            first_name = " ".join(name_data.get("given", ["Unknown"]))
            last_name = name_data.get("family", "Unknown")

            # Extract contact
            telecom = fhir_patient.get("telecom", [])
            phone = next((t["value"] for t in telecom if t.get("system") == "phone"), None)
            email = next((t["value"] for t in telecom if t.get("system") == "email"), None)

            # Extract address
            address_data = fhir_patient.get("address", [{}])
            address = None
            if address_data:
                addr = address_data[0]
                parts = [
                    " ".join(addr.get("line", [])),
                    addr.get("city", ""),
                    addr.get("state", ""),
                    addr.get("postalCode", "")
                ]
                address = ", ".join(p for p in parts if p)

            # Extract identifiers
            patient_id = fhir_patient.get("id", "")
            for identifier in fhir_patient.get("identifier", []):
                if identifier.get("type", {}).get("coding", [{}])[0].get("code") == "MR":
                    patient_id = identifier.get("value", patient_id)
                    break

            return {
                "patient_id": patient_id,
                "first_name": first_name,
                "last_name": last_name,
                "date_of_birth": fhir_patient.get("birthDate", ""),
                "gender": fhir_patient.get("gender", "other"),
                "phone": phone,
                "email": email,
                "address": address,
                "status": "active",
                "_fhir_id": fhir_patient.get("id"),
                "_source": "fhir_r4"
            }
        except Exception as e:
            logger.error(f"Error converting FHIR Patient: {e}")
            raise ValueError(f"Invalid FHIR Patient resource: {e}")

    def convert_observation_to_vitals(self, fhir_observation: dict, patient_id: str) -> dict:
        """Convert FHIR Observation resource to internal vitals format"""
        vitals = {"patient_id": patient_id}

        code = self._get_coding(fhir_observation)
        value = self._get_value(fhir_observation)
        effective = fhir_observation.get("effectiveDateTime", datetime.utcnow().isoformat())

        # Map LOINC codes to vital types
        VITAL_LOINC_MAP = {
            "8867-4": "heart_rate",
            "8480-6": "systolic_bp",
            "8462-4": "diastolic_bp",
            "8310-5": "temperature",
            "9279-1": "respiratory_rate",
            "2708-6": "oxygen_saturation",
            "59408-5": "oxygen_saturation",
            "2345-7": "blood_glucose",
            "2339-0": "blood_glucose",
        }

        vital_field = VITAL_LOINC_MAP.get(code)
        if vital_field and value is not None:
            vitals[vital_field] = value
        vitals["recorded_at"] = effective
        vitals["_fhir_code"] = code

        return vitals

    def convert_observation_to_lab(self, fhir_observation: dict, patient_id: str) -> dict:
        """Convert FHIR Observation resource to internal lab result format"""
        code = self._get_coding(fhir_observation)
        display = self._get_display(fhir_observation)
        value = self._get_value(fhir_observation)
        unit = self._get_unit(fhir_observation)

        # Reference range
        ref_range = fhir_observation.get("referenceRange", [{}])
        ref_low = None
        ref_high = None
        if ref_range:
            ref_low = ref_range[0].get("low", {}).get("value")
            ref_high = ref_range[0].get("high", {}).get("value")

        # Interpretation
        interpretation = fhir_observation.get("interpretation", [{}])
        interp_code = ""
        if interpretation:
            interp_code = interpretation[0].get("coding", [{}])[0].get("code", "")

        return {
            "patient_id": patient_id,
            "test_name": display or f"LOINC-{code}",
            "test_code": code,
            "value": value,
            "unit": unit,
            "reference_range_low": ref_low,
            "reference_range_high": ref_high,
            "test_date": fhir_observation.get("effectiveDateTime", datetime.utcnow().isoformat()),
            "status": "abnormal" if interp_code in ["H", "L", "HH", "LL", "A"] else "normal",
            "_fhir_id": fhir_observation.get("id"),
            "_source": "fhir_r4"
        }

    def convert_medication_request(self, fhir_med: dict, patient_id: str) -> dict:
        """Convert FHIR MedicationRequest to internal medication format"""
        # Extract drug name
        med_codeable = fhir_med.get("medicationCodeableConcept", {})
        drug_name = med_codeable.get("text", "")
        if not drug_name:
            codings = med_codeable.get("coding", [])
            if codings:
                drug_name = codings[0].get("display", codings[0].get("code", "Unknown"))

        # Extract dosage
        dosage_instructions = fhir_med.get("dosageInstruction", [{}])
        dosage = ""
        frequency = ""
        route = "oral"
        if dosage_instructions:
            di = dosage_instructions[0]
            dose_qty = di.get("doseAndRate", [{}])
            if dose_qty:
                dq = dose_qty[0].get("doseQuantity", {})
                dosage = f"{dq.get('value', '')} {dq.get('unit', '')}".strip()

            timing = di.get("timing", {}).get("code", {})
            frequency = timing.get("text", timing.get("coding", [{}])[0].get("display", "")) if timing else ""

            route_data = di.get("route", {})
            route = route_data.get("text", route_data.get("coding", [{}])[0].get("display", "oral")) if route_data else "oral"

        # Prescriber
        requester = fhir_med.get("requester", {})
        prescribed_by = requester.get("display", requester.get("reference", "Unknown"))

        return {
            "patient_id": patient_id,
            "drug_name": drug_name,
            "drug_code": med_codeable.get("coding", [{}])[0].get("code") if med_codeable.get("coding") else None,
            "dosage": dosage,
            "frequency": frequency,
            "route": route,
            "start_date": fhir_med.get("authoredOn", datetime.utcnow().isoformat()),
            "prescribed_by": prescribed_by,
            "status": self._map_fhir_med_status(fhir_med.get("status", "active")),
            "indication": fhir_med.get("reasonCode", [{}])[0].get("text", "") if fhir_med.get("reasonCode") else "",
            "_fhir_id": fhir_med.get("id"),
            "_source": "fhir_r4"
        }

    def convert_allergy(self, fhir_allergy: dict, patient_id: str) -> dict:
        """Convert FHIR AllergyIntolerance to internal allergy format"""
        substance = fhir_allergy.get("code", {})
        allergen = substance.get("text", "")
        if not allergen:
            codings = substance.get("coding", [])
            allergen = codings[0].get("display", "Unknown") if codings else "Unknown"

        reactions = fhir_allergy.get("reaction", [])
        reaction = ""
        severity = "moderate"
        if reactions:
            manifestations = reactions[0].get("manifestation", [{}])
            if manifestations:
                reaction = manifestations[0].get("coding", [{}])[0].get("display", "") \
                    if manifestations[0].get("coding") else manifestations[0].get("text", "")
            severity = reactions[0].get("severity", "moderate")

        return {
            "allergen": allergen,
            "reaction": reaction,
            "severity": severity,
            "noted_date": fhir_allergy.get("recordedDate"),
        }

    # Helper methods
    def _get_coding(self, observation: dict) -> str:
        code_data = observation.get("code", {}).get("coding", [{}])
        return code_data[0].get("code", "") if code_data else ""

    def _get_display(self, observation: dict) -> str:
        code_data = observation.get("code", {})
        display = code_data.get("text", "")
        if not display:
            codings = code_data.get("coding", [{}])
            display = codings[0].get("display", "") if codings else ""
        return display

    def _get_value(self, observation: dict) -> Optional[float]:
        vq = observation.get("valueQuantity", {})
        if vq:
            return vq.get("value")
        return None

    def _get_unit(self, observation: dict) -> str:
        vq = observation.get("valueQuantity", {})
        return vq.get("unit", vq.get("code", ""))

    def _map_fhir_med_status(self, fhir_status: str) -> str:
        status_map = {
            "active": "active",
            "completed": "completed",
            "cancelled": "discontinued",
            "stopped": "discontinued",
            "on-hold": "on_hold",
            "entered-in-error": "discontinued",
        }
        return status_map.get(fhir_status, "active")


# Singleton
fhir_converter = FHIRConverter()
