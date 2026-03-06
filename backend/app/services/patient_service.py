"""
Clinical Guardian - Patient Service
"""
from typing import List, Optional
from datetime import datetime, date
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.patient import PatientCreate, PatientResponse, PatientSummary
import logging

logger = logging.getLogger(__name__)


class PatientService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.collection = db.patients

    async def create_patient(self, patient: PatientCreate) -> dict:
        """Create a new patient record"""
        patient_dict = patient.model_dump()
        patient_dict["created_at"] = datetime.utcnow()
        patient_dict["updated_at"] = datetime.utcnow()
        patient_dict["risk_score"] = 0.0

        # Convert date to string for MongoDB
        if isinstance(patient_dict.get("date_of_birth"), date):
            patient_dict["date_of_birth"] = patient_dict["date_of_birth"].isoformat()

        result = await self.collection.insert_one(patient_dict)
        patient_dict["_id"] = str(result.inserted_id)
        logger.info(f"✅ Patient created: {patient.patient_id}")
        return patient_dict

    async def get_patient(self, patient_id: str) -> Optional[dict]:
        """Get patient by patient_id"""
        patient = await self.collection.find_one({"patient_id": patient_id})
        if patient:
            patient["_id"] = str(patient["_id"])
        return patient

    async def get_all_patients(
        self, skip: int = 0, limit: int = 50,
        status: Optional[str] = None, department: Optional[str] = None
    ) -> List[dict]:
        """Get all patients with optional filtering"""
        query = {}
        if status:
            query["status"] = status
        if department:
            query["department"] = department

        cursor = self.collection.find(query).skip(skip).limit(limit).sort("updated_at", -1)
        patients = []
        async for patient in cursor:
            patient["_id"] = str(patient["_id"])
            patients.append(patient)
        return patients

    async def update_patient(self, patient_id: str, update_data: dict) -> Optional[dict]:
        """Update patient record"""
        update_data["updated_at"] = datetime.utcnow()
        result = await self.collection.find_one_and_update(
            {"patient_id": patient_id},
            {"$set": update_data},
            return_document=True
        )
        if result:
            result["_id"] = str(result["_id"])
        return result

    async def get_patient_summary(self, patient_id: str) -> Optional[PatientSummary]:
        """Get patient summary with alert count"""
        patient = await self.get_patient(patient_id)
        if not patient:
            return None

        # Count active alerts
        alert_count = await self.db.alerts.count_documents({
            "patient_id": patient_id,
            "is_acknowledged": False
        })

        # Calculate age
        try:
            dob = patient.get("date_of_birth", "")
            if isinstance(dob, str):
                birth = date.fromisoformat(dob)
            else:
                birth = dob
            age = (date.today() - birth).days // 365
        except (ValueError, TypeError):
            age = 0

        return PatientSummary(
            patient_id=patient["patient_id"],
            name=f"{patient.get('first_name', '')} {patient.get('last_name', '')}",
            age=age,
            gender=patient.get("gender", ""),
            status=patient.get("status", "active"),
            department=patient.get("department"),
            risk_score=patient.get("risk_score", 0),
            active_alerts=alert_count,
            room_number=patient.get("room_number")
        )

    async def get_patient_count(self, status: Optional[str] = None) -> int:
        """Get total patient count"""
        query = {}
        if status:
            query["status"] = status
        return await self.collection.count_documents(query)

    async def get_full_patient_data(self, patient_id: str) -> Optional[dict]:
        """Get complete patient data including vitals, meds, labs for rule engine"""
        patient = await self.get_patient(patient_id)
        if not patient:
            return None

        # Get latest vitals
        latest_vitals = await self.db.vitals.find_one(
            {"patient_id": patient_id},
            sort=[("recorded_at", -1)]
        )
        if latest_vitals:
            latest_vitals["_id"] = str(latest_vitals["_id"])

        # Get active medications
        medications = []
        cursor = self.db.medications.find({"patient_id": patient_id, "status": "active"})
        async for med in cursor:
            med["_id"] = str(med["_id"])
            medications.append(med)

        # Get recent lab results
        lab_results = []
        cursor = self.db.lab_results.find(
            {"patient_id": patient_id}
        ).sort("test_date", -1).limit(20)
        async for lab in cursor:
            lab["_id"] = str(lab["_id"])
            lab_results.append(lab)

        patient["latest_vitals"] = latest_vitals
        patient["medications"] = medications
        patient["lab_results"] = lab_results

        return patient

    async def delete_patient(self, patient_id: str) -> bool:
        """Delete patient and all related data"""
        result = await self.collection.delete_one({"patient_id": patient_id})
        if result.deleted_count > 0:
            # Clean up related collections
            await self.db.vitals.delete_many({"patient_id": patient_id})
            await self.db.medications.delete_many({"patient_id": patient_id})
            await self.db.lab_results.delete_many({"patient_id": patient_id})
            await self.db.alerts.delete_many({"patient_id": patient_id})
            await self.db.recommendations.delete_many({"patient_id": patient_id})
            await self.db.clinical_timeline.delete_many({"patient_id": patient_id})
            await self.db.workflow_events.delete_many({"patient_id": patient_id})
            logger.info(f"🗑️ Patient {patient_id} and related data deleted")
            return True
        return False
