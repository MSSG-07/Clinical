"""
Clinical Guardian - HL7 v2.x Message Parser
Parses HL7 v2.x messages into standardized format.
"""
from typing import Dict, Any, Optional, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class HL7Parser:
    """
    Parses HL7 v2.x messages (ADT, ORU, ORM, etc.)
    Converts segments to internal Clinical Guardian format.
    """

    def parse_message(self, raw_message: str) -> Dict[str, Any]:
        """Parse a raw HL7 v2.x message"""
        segments = raw_message.strip().split("\r")
        if not segments:
            segments = raw_message.strip().split("\n")

        parsed = {
            "segments": {},
            "message_type": "",
            "patient_data": {},
            "observations": [],
        }

        for segment in segments:
            fields = segment.split("|")
            segment_type = fields[0] if fields else ""

            if segment_type == "MSH":
                parsed["segments"]["MSH"] = self._parse_msh(fields)
                parsed["message_type"] = parsed["segments"]["MSH"].get("message_type", "")
            elif segment_type == "PID":
                parsed["segments"]["PID"] = self._parse_pid(fields)
                parsed["patient_data"] = self._pid_to_patient(parsed["segments"]["PID"])
            elif segment_type == "OBX":
                obs = self._parse_obx(fields)
                parsed["observations"].append(obs)
            elif segment_type == "PV1":
                parsed["segments"]["PV1"] = self._parse_pv1(fields)
            elif segment_type == "AL1":
                if "allergies" not in parsed:
                    parsed["allergies"] = []
                parsed["allergies"].append(self._parse_al1(fields))
            elif segment_type == "RXA":
                if "medications" not in parsed:
                    parsed["medications"] = []
                parsed["medications"].append(self._parse_rxa(fields))

        return parsed

    def _parse_msh(self, fields: List[str]) -> dict:
        """Parse MSH (Message Header) segment"""
        return {
            "encoding_chars": fields[1] if len(fields) > 1 else "",
            "sending_app": fields[2] if len(fields) > 2 else "",
            "sending_facility": fields[3] if len(fields) > 3 else "",
            "receiving_app": fields[4] if len(fields) > 4 else "",
            "receiving_facility": fields[5] if len(fields) > 5 else "",
            "timestamp": fields[6] if len(fields) > 6 else "",
            "message_type": fields[8] if len(fields) > 8 else "",
            "message_control_id": fields[9] if len(fields) > 9 else "",
            "version": fields[11] if len(fields) > 11 else "",
        }

    def _parse_pid(self, fields: List[str]) -> dict:
        """Parse PID (Patient Identification) segment"""
        return {
            "set_id": fields[1] if len(fields) > 1 else "",
            "patient_id_external": fields[2] if len(fields) > 2 else "",
            "patient_id_internal": fields[3] if len(fields) > 3 else "",
            "alternate_id": fields[4] if len(fields) > 4 else "",
            "patient_name": fields[5] if len(fields) > 5 else "",
            "mother_maiden_name": fields[6] if len(fields) > 6 else "",
            "date_of_birth": fields[7] if len(fields) > 7 else "",
            "gender": fields[8] if len(fields) > 8 else "",
            "patient_alias": fields[9] if len(fields) > 9 else "",
            "race": fields[10] if len(fields) > 10 else "",
            "address": fields[11] if len(fields) > 11 else "",
            "phone_home": fields[13] if len(fields) > 13 else "",
            "phone_business": fields[14] if len(fields) > 14 else "",
        }

    def _parse_obx(self, fields: List[str]) -> dict:
        """Parse OBX (Observation/Result) segment"""
        return {
            "set_id": fields[1] if len(fields) > 1 else "",
            "value_type": fields[2] if len(fields) > 2 else "",
            "observation_id": fields[3] if len(fields) > 3 else "",
            "observation_sub_id": fields[4] if len(fields) > 4 else "",
            "observation_value": fields[5] if len(fields) > 5 else "",
            "units": fields[6] if len(fields) > 6 else "",
            "reference_range": fields[7] if len(fields) > 7 else "",
            "abnormal_flags": fields[8] if len(fields) > 8 else "",
            "observation_status": fields[11] if len(fields) > 11 else "",
            "observation_datetime": fields[14] if len(fields) > 14 else "",
        }

    def _parse_pv1(self, fields: List[str]) -> dict:
        """Parse PV1 (Patient Visit) segment"""
        return {
            "set_id": fields[1] if len(fields) > 1 else "",
            "patient_class": fields[2] if len(fields) > 2 else "",
            "assigned_location": fields[3] if len(fields) > 3 else "",
            "admission_type": fields[4] if len(fields) > 4 else "",
            "attending_doctor": fields[7] if len(fields) > 7 else "",
            "hospital_service": fields[10] if len(fields) > 10 else "",
            "admit_datetime": fields[44] if len(fields) > 44 else "",
        }

    def _parse_al1(self, fields: List[str]) -> dict:
        """Parse AL1 (Allergy Information) segment"""
        return {
            "set_id": fields[1] if len(fields) > 1 else "",
            "allergy_type": fields[2] if len(fields) > 2 else "",
            "allergen": fields[3] if len(fields) > 3 else "",
            "severity": fields[4] if len(fields) > 4 else "",
            "reaction": fields[5] if len(fields) > 5 else "",
        }

    def _parse_rxa(self, fields: List[str]) -> dict:
        """Parse RXA (Pharmacy Administration) segment"""
        return {
            "give_sub_id": fields[1] if len(fields) > 1 else "",
            "admin_sub_id": fields[2] if len(fields) > 2 else "",
            "admin_start_datetime": fields[3] if len(fields) > 3 else "",
            "admin_end_datetime": fields[4] if len(fields) > 4 else "",
            "admin_code": fields[5] if len(fields) > 5 else "",
            "admin_amount": fields[6] if len(fields) > 6 else "",
            "admin_units": fields[7] if len(fields) > 7 else "",
        }

    def _pid_to_patient(self, pid: dict) -> dict:
        """Convert PID segment data to internal patient format"""
        name_parts = pid.get("patient_name", "").split("^")
        last_name = name_parts[0] if name_parts else ""
        first_name = name_parts[1] if len(name_parts) > 1 else ""

        # Parse DOB
        dob_raw = pid.get("date_of_birth", "")
        dob = ""
        if len(dob_raw) >= 8:
            dob = f"{dob_raw[:4]}-{dob_raw[4:6]}-{dob_raw[6:8]}"

        # Map gender
        gender_map = {"M": "male", "F": "female"}
        gender = gender_map.get(pid.get("gender", ""), "other")

        # Extract patient ID
        patient_id = pid.get("patient_id_internal", "").split("^")[0]

        return {
            "patient_id": patient_id,
            "first_name": first_name,
            "last_name": last_name,
            "date_of_birth": dob,
            "gender": gender,
            "phone": pid.get("phone_home", "").split("^")[0],
            "address": pid.get("address", "").replace("^", ", "),
            "_source": "hl7_v2"
        }


# Singleton
hl7_parser = HL7Parser()
