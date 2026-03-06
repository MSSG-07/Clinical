"""
Clinical Guardian - Seed Demo Data API
Creates realistic sample patient data for demonstration purposes.
"""
from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from datetime import datetime, timedelta
import random

router = APIRouter()


@router.post("/demo-data")
async def seed_demo_data(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Seed the database with realistic demo patient data"""

    # Clear existing data
    for collection in ["patients", "vitals", "medications", "lab_results", "alerts", "recommendations", "clinical_timeline", "workflow_events"]:
        await db[collection].delete_many({})

    patients_data = [
        {
            "patient_id": "P-1001",
            "first_name": "Rajesh",
            "last_name": "Kumar",
            "date_of_birth": "1958-03-15",
            "gender": "male",
            "blood_type": "B+",
            "phone": "+91-9876543210",
            "email": "rajesh.kumar@email.com",
            "address": "42 MG Road, Bangalore, Karnataka",
            "allergies": [
                {"allergen": "Penicillin", "reaction": "Anaphylaxis", "severity": "severe"},
                {"allergen": "Sulfa", "reaction": "Rash", "severity": "moderate"}
            ],
            "diagnoses": [
                {"code": "I10", "description": "Essential Hypertension", "diagnosed_date": "2020-05-10T00:00:00", "status": "chronic"},
                {"code": "E11.9", "description": "Type 2 Diabetes Mellitus", "diagnosed_date": "2019-08-22T00:00:00", "status": "chronic"},
                {"code": "I25.10", "description": "Coronary Artery Disease", "diagnosed_date": "2023-01-15T00:00:00", "status": "active"}
            ],
            "medical_history": ["MI in 2023", "Hypertension since 2020", "Type 2 Diabetes", "CAD", "Former smoker"],
            "status": "critical",
            "admission_date": (datetime.utcnow() - timedelta(days=3)).isoformat(),
            "department": "Cardiology",
            "attending_physician": "Dr. Anita Sharma",
            "room_number": "ICU-204",
            "notes": "Post-MI recovery. Monitoring for arrhythmias.",
            "emergency_contact": {"name": "Suman Kumar", "relationship": "Wife", "phone": "+91-9876543211"}
        },
        {
            "patient_id": "P-1002",
            "first_name": "Priya",
            "last_name": "Patel",
            "date_of_birth": "1985-07-22",
            "gender": "female",
            "blood_type": "O+",
            "phone": "+91-9123456789",
            "allergies": [
                {"allergen": "Aspirin", "reaction": "Bronchospasm", "severity": "moderate"}
            ],
            "diagnoses": [
                {"code": "J18.9", "description": "Pneumonia, unspecified", "diagnosed_date": (datetime.utcnow() - timedelta(days=2)).isoformat(), "status": "active"},
                {"code": "J44.1", "description": "COPD with acute exacerbation", "diagnosed_date": "2022-11-01T00:00:00", "status": "chronic"}
            ],
            "medical_history": ["COPD", "Recurrent pneumonia", "Non-smoker"],
            "status": "active",
            "admission_date": (datetime.utcnow() - timedelta(days=2)).isoformat(),
            "department": "Pulmonology",
            "attending_physician": "Dr. Vikram Reddy",
            "room_number": "W-312",
            "emergency_contact": {"name": "Amit Patel", "relationship": "Husband", "phone": "+91-9123456790"}
        },
        {
            "patient_id": "P-1003",
            "first_name": "Mohammed",
            "last_name": "Ali",
            "date_of_birth": "1972-11-08",
            "gender": "male",
            "blood_type": "A-",
            "phone": "+91-9988776655",
            "allergies": [],
            "diagnoses": [
                {"code": "N18.3", "description": "Chronic Kidney Disease Stage 3", "diagnosed_date": "2021-06-15T00:00:00", "status": "chronic"},
                {"code": "I10", "description": "Hypertension", "diagnosed_date": "2018-03-20T00:00:00", "status": "chronic"},
                {"code": "E11.65", "description": "Type 2 Diabetes with Hyperglycemia", "diagnosed_date": "2017-09-10T00:00:00", "status": "chronic"}
            ],
            "medical_history": ["CKD Stage 3", "Hypertension", "Diabetes", "Diabetic nephropathy"],
            "status": "active",
            "admission_date": (datetime.utcnow() - timedelta(days=5)).isoformat(),
            "department": "Nephrology",
            "attending_physician": "Dr. Meera Iyer",
            "room_number": "W-105",
            "emergency_contact": {"name": "Fatima Ali", "relationship": "Wife", "phone": "+91-9988776656"}
        },
        {
            "patient_id": "P-1004",
            "first_name": "Lakshmi",
            "last_name": "Devi",
            "date_of_birth": "1945-02-28",
            "gender": "female",
            "blood_type": "AB+",
            "phone": "+91-9554433221",
            "allergies": [
                {"allergen": "Codeine", "reaction": "Nausea/Vomiting", "severity": "moderate"},
                {"allergen": "Latex", "reaction": "Contact Dermatitis", "severity": "mild"}
            ],
            "diagnoses": [
                {"code": "I48.91", "description": "Atrial Fibrillation", "diagnosed_date": "2022-04-10T00:00:00", "status": "chronic"},
                {"code": "I50.9", "description": "Heart Failure, Unspecified", "diagnosed_date": "2023-07-01T00:00:00", "status": "active"},
                {"code": "J44.0", "description": "COPD with Lower Respiratory Infection", "diagnosed_date": (datetime.utcnow() - timedelta(days=1)).isoformat(), "status": "active"}
            ],
            "medical_history": ["Atrial Fibrillation", "Heart Failure", "COPD", "Osteoporosis", "Falls history x2"],
            "status": "critical",
            "admission_date": (datetime.utcnow() - timedelta(days=1)).isoformat(),
            "department": "Internal Medicine",
            "attending_physician": "Dr. Suresh Nair",
            "room_number": "ICU-107",
            "notes": "Elderly patient, high fall risk. On anticoagulation.",
            "emergency_contact": {"name": "Ramesh Devi", "relationship": "Son", "phone": "+91-9554433222"}
        },
        {
            "patient_id": "P-1005",
            "first_name": "Arjun",
            "last_name": "Singh",
            "date_of_birth": "1990-09-14",
            "gender": "male",
            "blood_type": "O-",
            "phone": "+91-8877665544",
            "allergies": [],
            "diagnoses": [
                {"code": "S72.001A", "description": "Fracture of right femur", "diagnosed_date": (datetime.utcnow() - timedelta(hours=12)).isoformat(), "status": "active"},
                {"code": "T79.4", "description": "Traumatic Shock", "diagnosed_date": (datetime.utcnow() - timedelta(hours=12)).isoformat(), "status": "active"}
            ],
            "medical_history": ["No significant PMH"],
            "status": "active",
            "admission_date": (datetime.utcnow() - timedelta(hours=12)).isoformat(),
            "department": "Orthopedics",
            "attending_physician": "Dr. Kavita Menon",
            "room_number": "S-205",
            "notes": "Post-MVA. Awaiting surgical repair."
        }
    ]

    # Insert patients
    for p in patients_data:
        p["created_at"] = datetime.utcnow()
        p["updated_at"] = datetime.utcnow()
        p["risk_score"] = 0.0
        await db.patients.insert_one(p)

    # Generate vitals for each patient
    vitals_records = []
    now = datetime.utcnow()

    # P-1001 (Critical cardiac patient - elevated vitals)
    for i in range(24):
        t = now - timedelta(hours=24-i)
        vitals_records.append({
            "patient_id": "P-1001",
            "heart_rate": random.uniform(88, 115),
            "systolic_bp": random.uniform(145, 180),
            "diastolic_bp": random.uniform(85, 105),
            "temperature": random.uniform(37.0, 37.8),
            "respiratory_rate": random.uniform(18, 24),
            "oxygen_saturation": random.uniform(93, 97),
            "blood_glucose": random.uniform(160, 240),
            "pain_level": random.randint(3, 6),
            "consciousness_level": "Alert",
            "recorded_at": t,
            "status": "warning",
            "abnormal_flags": ["heart_rate_high", "systolic_bp_high", "blood_glucose_high"]
        })

    # P-1002 (Pneumonia patient - respiratory issues)
    for i in range(24):
        t = now - timedelta(hours=24-i)
        vitals_records.append({
            "patient_id": "P-1002",
            "heart_rate": random.uniform(85, 105),
            "systolic_bp": random.uniform(110, 130),
            "diastolic_bp": random.uniform(70, 85),
            "temperature": random.uniform(38.2, 39.5),
            "respiratory_rate": random.uniform(22, 30),
            "oxygen_saturation": random.uniform(89, 94),
            "blood_glucose": random.uniform(90, 120),
            "pain_level": random.randint(2, 5),
            "consciousness_level": "Alert",
            "recorded_at": t,
            "status": "warning",
            "abnormal_flags": ["temperature_high", "respiratory_rate_high", "oxygen_saturation_low"]
        })

    # P-1003 (CKD patient)
    for i in range(24):
        t = now - timedelta(hours=24-i)
        vitals_records.append({
            "patient_id": "P-1003",
            "heart_rate": random.uniform(72, 88),
            "systolic_bp": random.uniform(135, 165),
            "diastolic_bp": random.uniform(80, 100),
            "temperature": random.uniform(36.5, 37.2),
            "respiratory_rate": random.uniform(14, 20),
            "oxygen_saturation": random.uniform(95, 98),
            "blood_glucose": random.uniform(180, 280),
            "consciousness_level": "Alert",
            "recorded_at": t,
            "status": "warning",
            "abnormal_flags": ["systolic_bp_high", "blood_glucose_high"]
        })

    # P-1004 (Elderly critical - sepsis suspect)
    for i in range(24):
        t = now - timedelta(hours=24-i)
        temp = random.uniform(38.5, 39.8) if i > 12 else random.uniform(37.0, 38.0)
        hr = random.uniform(95, 125) if i > 12 else random.uniform(75, 95)
        rr = random.uniform(22, 32) if i > 12 else random.uniform(16, 22)
        sbp = random.uniform(85, 105) if i > 12 else random.uniform(110, 130)
        vitals_records.append({
            "patient_id": "P-1004",
            "heart_rate": hr,
            "systolic_bp": sbp,
            "diastolic_bp": random.uniform(55, 75),
            "temperature": temp,
            "respiratory_rate": rr,
            "oxygen_saturation": random.uniform(88, 94),
            "blood_glucose": random.uniform(85, 130),
            "pain_level": random.randint(4, 8),
            "consciousness_level": "Voice" if i > 18 else "Alert",
            "recorded_at": t,
            "status": "critical" if i > 12 else "warning",
            "abnormal_flags": ["temperature_high", "heart_rate_high", "respiratory_rate_high", "systolic_bp_low"] if i > 12 else []
        })

    # P-1005 (Trauma patient)
    for i in range(12):
        t = now - timedelta(hours=12-i)
        vitals_records.append({
            "patient_id": "P-1005",
            "heart_rate": random.uniform(90, 115),
            "systolic_bp": random.uniform(95, 120),
            "diastolic_bp": random.uniform(60, 80),
            "temperature": random.uniform(36.5, 37.5),
            "respiratory_rate": random.uniform(18, 26),
            "oxygen_saturation": random.uniform(94, 98),
            "pain_level": random.randint(6, 9),
            "consciousness_level": "Alert",
            "recorded_at": t,
            "status": "warning",
            "abnormal_flags": ["heart_rate_high", "pain_high"]
        })

    if vitals_records:
        await db.vitals.insert_many(vitals_records)

    # Medications
    medications_data = [
        # P-1001
        {"patient_id": "P-1001", "drug_name": "Metoprolol", "generic_name": "Metoprolol Succinate", "dosage": "50mg", "frequency": "BID", "route": "oral", "start_date": (now - timedelta(days=3)).isoformat(), "prescribed_by": "Dr. Anita Sharma", "status": "active", "indication": "Heart rate control post-MI"},
        {"patient_id": "P-1001", "drug_name": "Aspirin", "generic_name": "Acetylsalicylic acid", "dosage": "81mg", "frequency": "OD", "route": "oral", "start_date": (now - timedelta(days=3)).isoformat(), "prescribed_by": "Dr. Anita Sharma", "status": "active", "indication": "Antiplatelet therapy"},
        {"patient_id": "P-1001", "drug_name": "Atorvastatin", "generic_name": "Atorvastatin Calcium", "dosage": "80mg", "frequency": "OD", "route": "oral", "start_date": (now - timedelta(days=3)).isoformat(), "prescribed_by": "Dr. Anita Sharma", "status": "active", "indication": "Lipid management"},
        {"patient_id": "P-1001", "drug_name": "Metformin", "generic_name": "Metformin HCl", "dosage": "500mg", "frequency": "BID", "route": "oral", "start_date": (now - timedelta(days=90)).isoformat(), "prescribed_by": "Dr. Anita Sharma", "status": "active", "indication": "Diabetes management"},
        {"patient_id": "P-1001", "drug_name": "Lisinopril", "generic_name": "Lisinopril", "dosage": "10mg", "frequency": "OD", "route": "oral", "start_date": (now - timedelta(days=3)).isoformat(), "prescribed_by": "Dr. Anita Sharma", "status": "active", "indication": "BP control and cardiac remodeling"},
        # P-1002
        {"patient_id": "P-1002", "drug_name": "Azithromycin", "dosage": "500mg", "frequency": "OD", "route": "IV", "start_date": (now - timedelta(days=2)).isoformat(), "prescribed_by": "Dr. Vikram Reddy", "status": "active", "indication": "Pneumonia treatment"},
        {"patient_id": "P-1002", "drug_name": "Salbutamol", "dosage": "2.5mg", "frequency": "Q4H PRN", "route": "nebulizer", "start_date": (now - timedelta(days=2)).isoformat(), "prescribed_by": "Dr. Vikram Reddy", "status": "active", "indication": "Bronchospasm relief"},
        {"patient_id": "P-1002", "drug_name": "Prednisolone", "dosage": "40mg", "frequency": "OD", "route": "oral", "start_date": (now - timedelta(days=2)).isoformat(), "prescribed_by": "Dr. Vikram Reddy", "status": "active", "indication": "COPD exacerbation"},
        # P-1003
        {"patient_id": "P-1003", "drug_name": "Losartan", "dosage": "50mg", "frequency": "OD", "route": "oral", "start_date": (now - timedelta(days=30)).isoformat(), "prescribed_by": "Dr. Meera Iyer", "status": "active", "indication": "Hypertension and renoprotection"},
        {"patient_id": "P-1003", "drug_name": "Insulin Glargine", "dosage": "20 units", "frequency": "OD at bedtime", "route": "subcutaneous", "start_date": (now - timedelta(days=60)).isoformat(), "prescribed_by": "Dr. Meera Iyer", "status": "active", "indication": "Diabetes management"},
        {"patient_id": "P-1003", "drug_name": "Calcium Carbonate", "dosage": "500mg", "frequency": "TID", "route": "oral", "start_date": (now - timedelta(days=30)).isoformat(), "prescribed_by": "Dr. Meera Iyer", "status": "active", "indication": "Phosphate binder CKD"},
        # P-1004
        {"patient_id": "P-1004", "drug_name": "Warfarin", "generic_name": "Warfarin Sodium", "dosage": "5mg", "frequency": "OD", "route": "oral", "start_date": (now - timedelta(days=180)).isoformat(), "prescribed_by": "Dr. Suresh Nair", "status": "active", "indication": "Atrial fibrillation anticoagulation"},
        {"patient_id": "P-1004", "drug_name": "Digoxin", "dosage": "0.125mg", "frequency": "OD", "route": "oral", "start_date": (now - timedelta(days=90)).isoformat(), "prescribed_by": "Dr. Suresh Nair", "status": "active", "indication": "AF rate control"},
        {"patient_id": "P-1004", "drug_name": "Furosemide", "dosage": "40mg", "frequency": "BID", "route": "IV", "start_date": (now - timedelta(days=1)).isoformat(), "prescribed_by": "Dr. Suresh Nair", "status": "active", "indication": "Heart failure volume overload"},
        {"patient_id": "P-1004", "drug_name": "Ceftriaxone", "dosage": "2g", "frequency": "OD", "route": "IV", "start_date": (now - timedelta(days=1)).isoformat(), "prescribed_by": "Dr. Suresh Nair", "status": "active", "indication": "Respiratory infection"},
        # P-1005
        {"patient_id": "P-1005", "drug_name": "Morphine", "dosage": "4mg", "frequency": "Q4H PRN", "route": "IV", "start_date": (now - timedelta(hours=10)).isoformat(), "prescribed_by": "Dr. Kavita Menon", "status": "active", "indication": "Pain management"},
        {"patient_id": "P-1005", "drug_name": "Cefazolin", "dosage": "2g", "frequency": "Q8H", "route": "IV", "start_date": (now - timedelta(hours=10)).isoformat(), "prescribed_by": "Dr. Kavita Menon", "status": "active", "indication": "Surgical prophylaxis"},
        {"patient_id": "P-1005", "drug_name": "Enoxaparin", "dosage": "40mg", "frequency": "OD", "route": "subcutaneous", "start_date": (now - timedelta(hours=6)).isoformat(), "prescribed_by": "Dr. Kavita Menon", "status": "active", "indication": "DVT prophylaxis"},
    ]

    for med in medications_data:
        med["created_at"] = datetime.utcnow()
        med["interaction_warnings"] = []
        med["allergy_warnings"] = []
    await db.medications.insert_many(medications_data)

    # Lab Results
    lab_results_data = [
        # P-1001 Labs
        {"patient_id": "P-1001", "test_name": "Troponin", "value": 0.15, "unit": "ng/mL", "category": "cardiac", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=6)).isoformat()},
        {"patient_id": "P-1001", "test_name": "BNP", "value": 245, "unit": "pg/mL", "category": "cardiac", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=6)).isoformat()},
        {"patient_id": "P-1001", "test_name": "Glucose", "value": 210, "unit": "mg/dL", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=4)).isoformat()},
        {"patient_id": "P-1001", "test_name": "HbA1c", "value": 8.2, "unit": "%", "category": "endocrine", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(days=1)).isoformat()},
        {"patient_id": "P-1001", "test_name": "Creatinine", "value": 1.1, "unit": "mg/dL", "category": "chemistry", "status": "normal", "is_abnormal": False, "test_date": (now - timedelta(hours=12)).isoformat()},
        {"patient_id": "P-1001", "test_name": "Potassium", "value": 4.8, "unit": "mEq/L", "category": "chemistry", "status": "normal", "is_abnormal": False, "test_date": (now - timedelta(hours=12)).isoformat()},
        {"patient_id": "P-1001", "test_name": "Hemoglobin", "value": 11.5, "unit": "g/dL", "category": "hematology", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "low", "test_date": (now - timedelta(hours=12)).isoformat()},

        # P-1002 Labs (possible sepsis markers)
        {"patient_id": "P-1002", "test_name": "WBC", "value": 15.8, "unit": "x10^9/L", "category": "hematology", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=8)).isoformat()},
        {"patient_id": "P-1002", "test_name": "CRP", "value": 85.0, "unit": "mg/L", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=8)).isoformat()},
        {"patient_id": "P-1002", "test_name": "Procalcitonin", "value": 1.2, "unit": "ng/mL", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=8)).isoformat()},
        {"patient_id": "P-1002", "test_name": "Lactate", "value": 2.8, "unit": "mmol/L", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=4)).isoformat()},

        # P-1003 Labs (CKD markers)
        {"patient_id": "P-1003", "test_name": "Creatinine", "value": 3.2, "unit": "mg/dL", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=12)).isoformat()},
        {"patient_id": "P-1003", "test_name": "BUN", "value": 45, "unit": "mg/dL", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=12)).isoformat()},
        {"patient_id": "P-1003", "test_name": "Potassium", "value": 5.8, "unit": "mEq/L", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=6)).isoformat()},
        {"patient_id": "P-1003", "test_name": "Hemoglobin", "value": 9.5, "unit": "g/dL", "category": "hematology", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "low", "test_date": (now - timedelta(hours=12)).isoformat()},
        {"patient_id": "P-1003", "test_name": "Calcium", "value": 7.8, "unit": "mg/dL", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "low", "test_date": (now - timedelta(hours=12)).isoformat()},
        {"patient_id": "P-1003", "test_name": "HbA1c", "value": 9.1, "unit": "%", "category": "endocrine", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(days=2)).isoformat()},

        # P-1004 Labs (Sepsis developing)
        {"patient_id": "P-1004", "test_name": "WBC", "value": 18.5, "unit": "x10^9/L", "category": "hematology", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=4)).isoformat()},
        {"patient_id": "P-1004", "test_name": "Lactate", "value": 4.2, "unit": "mmol/L", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=2)).isoformat()},
        {"patient_id": "P-1004", "test_name": "Procalcitonin", "value": 3.5, "unit": "ng/mL", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=4)).isoformat()},
        {"patient_id": "P-1004", "test_name": "CRP", "value": 120.0, "unit": "mg/L", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=4)).isoformat()},
        {"patient_id": "P-1004", "test_name": "INR", "value": 2.8, "unit": "", "category": "coagulation", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=6)).isoformat()},
        {"patient_id": "P-1004", "test_name": "Creatinine", "value": 1.8, "unit": "mg/dL", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=6)).isoformat()},

        # P-1005 Labs (Trauma)
        {"patient_id": "P-1005", "test_name": "Hemoglobin", "value": 10.2, "unit": "g/dL", "category": "hematology", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "low", "test_date": (now - timedelta(hours=8)).isoformat()},
        {"patient_id": "P-1005", "test_name": "Hematocrit", "value": 31.0, "unit": "%", "category": "hematology", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "low", "test_date": (now - timedelta(hours=8)).isoformat()},
        {"patient_id": "P-1005", "test_name": "Lactate", "value": 3.1, "unit": "mmol/L", "category": "chemistry", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=6)).isoformat()},
        {"patient_id": "P-1005", "test_name": "D-Dimer", "value": 1200, "unit": "ng/mL", "category": "coagulation", "status": "abnormal", "is_abnormal": True, "abnormal_direction": "high", "test_date": (now - timedelta(hours=6)).isoformat()},
    ]

    for lab in lab_results_data:
        lab["created_at"] = datetime.utcnow()
    await db.lab_results.insert_many(lab_results_data)

    # Create sample alerts
    alerts_data = [
        {"patient_id": "P-1001", "title": "🚨 Elevated Troponin", "message": "Troponin level 0.15 ng/mL (Normal: <0.04). Indicates ongoing myocardial injury.", "severity": "critical", "category": "lab_result", "source": "lab_analysis_engine", "indicators": ["Troponin: 0.15 ng/mL", "Post-MI monitoring"], "evidence": "Elevated cardiac biomarkers post-MI per ACC/AHA guidelines", "recommended_action": "Serial troponin monitoring Q6H. Cardiology follow-up. Assess for re-infarction.", "is_acknowledged": False, "created_at": now - timedelta(hours=6)},
        {"patient_id": "P-1001", "title": "⚠️ Persistent Hyperglycemia", "message": "Blood glucose consistently >200 mg/dL. HbA1c 8.2% indicating poor glycemic control.", "severity": "warning", "category": "lab_result", "source": "lab_analysis_engine", "indicators": ["Glucose: 210 mg/dL", "HbA1c: 8.2%"], "recommended_action": "Adjust insulin regimen. Endocrinology consult recommended.", "is_acknowledged": False, "created_at": now - timedelta(hours=4)},
        {"patient_id": "P-1002", "title": "🟡 Moderate Sepsis Risk", "message": "Patient shows moderate sepsis risk. qSOFA: 1/3, SIRS: 3/4. Elevated WBC, CRP, and Procalcitonin.", "severity": "critical", "category": "sepsis_risk", "source": "sepsis_detection_engine", "indicators": ["SIRS: Temperature >38.3°C", "SIRS: Heart rate >90", "SIRS: Respiratory rate >20", "Elevated WBC: 15.8", "Procalcitonin: 1.2"], "evidence": "Based on Sepsis-3 guidelines", "recommended_action": "Blood cultures, continue antibiotics, monitor lactate, increase vital monitoring.", "is_acknowledged": False, "created_at": now - timedelta(hours=3)},
        {"patient_id": "P-1004", "title": "🔴 HIGH Sepsis Risk Detected", "message": "Patient shows HIGH sepsis risk. qSOFA: 2/3, SIRS: 3/4. Lactate 4.2 mmol/L.", "severity": "emergency", "category": "sepsis_risk", "source": "sepsis_detection_engine", "indicators": ["qSOFA: RR ≥22", "qSOFA: SBP ≤100", "SIRS: Temperature >38.3°C", "SIRS: HR >90", "Lactate critically elevated: 4.2 mmol/L", "Procalcitonin: 3.5 ng/mL"], "evidence": "Based on Sepsis-3 definition (Singer M et al. JAMA 2016)", "recommended_action": "IMMEDIATE: Initiate Sepsis Bundle. 1) Blood cultures 2) Broad-spectrum antibiotics within 1hr 3) IV crystalloid 30mL/kg 4) Reassess perfusion.", "is_acknowledged": False, "created_at": now - timedelta(hours=1)},
        {"patient_id": "P-1004", "title": "⚠️ Fall Risk - Elderly Patient", "message": "81-year-old patient with altered consciousness, anticoagulation, and multiple fall risk factors.", "severity": "warning", "category": "fall_risk", "source": "risk_calculator", "indicators": ["Age >80", "Altered consciousness", "On anticoagulation (Warfarin)", "Fall history x2"], "recommended_action": "Implement fall prevention protocol. Bed alarm, non-slip footwear, assist with mobility.", "is_acknowledged": False, "created_at": now - timedelta(hours=2)},
        {"patient_id": "P-1003", "title": "🚨 Critical Potassium Level", "message": "Potassium 5.8 mEq/L (Panic >6.5). Dangerously elevated in CKD patient.", "severity": "critical", "category": "lab_result", "source": "lab_analysis_engine", "indicators": ["Potassium: 5.8 mEq/L", "CKD Stage 3 baseline"], "recommended_action": "Stat ECG. Consider kayexalate or calcium gluconate if >6.0. Nephrology consult.", "is_acknowledged": False, "created_at": now - timedelta(hours=5)},
        {"patient_id": "P-1005", "title": "⚠️ Post-Trauma Lactate Elevation", "message": "Lactate 3.1 mmol/L indicating tissue hypoperfusion post-MVA.", "severity": "warning", "category": "deterioration", "source": "lab_analysis_engine", "indicators": ["Lactate: 3.1 mmol/L", "Post-traumatic shock"], "recommended_action": "Continue fluid resuscitation. Monitor for ongoing hemorrhage. Repeat lactate in 2 hours.", "is_acknowledged": False, "created_at": now - timedelta(hours=5)},
    ]
    await db.alerts.insert_many(alerts_data)

    # Create recommendations
    recommendations_data = [
        {"patient_id": "P-1001", "title": "Adjust Insulin Regimen", "description": "HbA1c 8.2% and persistent hyperglycemia suggest inadequate glycemic control. Consider basal-bolus insulin.", "priority": "high", "category": "medication", "rationale": "HbA1c >7% per ADA guidelines requires treatment intensification", "status": "pending", "suggested_actions": ["Endocrinology consult", "Switch to basal-bolus insulin", "Continuous glucose monitoring"], "created_at": now},
        {"patient_id": "P-1001", "title": "Cardiac Rehabilitation Referral", "description": "Post-MI patient would benefit from structured cardiac rehabilitation program.", "priority": "medium", "category": "referral", "rationale": "ACC/AHA Class I recommendation for post-MI patients", "status": "pending", "suggested_actions": ["Refer to cardiac rehab program", "Exercise stress test before discharge"], "created_at": now},
        {"patient_id": "P-1002", "title": "Escalate Antibiotic Therapy", "description": "Rising inflammatory markers despite current antibiotics. Consider broadening coverage.", "priority": "high", "category": "medication", "rationale": "WBC 15.8, CRP 85, Procalcitonin 1.2 despite 48h antibiotics", "status": "pending", "suggested_actions": ["Blood cultures before change", "Consider Piperacillin-Tazobactam", "Add Pneumococcal coverage"], "created_at": now},
        {"patient_id": "P-1004", "title": "Initiate Sepsis Protocol", "description": "HIGH sepsis risk. Immediate hour-1 bundle required.", "priority": "urgent", "category": "procedure", "rationale": "qSOFA ≥2, Lactate >4, Procalcitonin >2", "status": "pending", "suggested_actions": ["Blood cultures x2 before antibiotics", "Broad-spectrum IV antibiotics within 1 hour", "30mL/kg crystalloid bolus", "Vasopressors if MAP <65 after fluids", "Monitor UOP hourly"], "created_at": now},
        {"patient_id": "P-1003", "title": "Nephrology Consultation", "description": "Progressive CKD with hyperkalemia. Assess need for dialysis preparation.", "priority": "high", "category": "referral", "rationale": "Creatinine 3.2, K+ 5.8, declining renal function", "status": "pending", "suggested_actions": ["Formal GFR calculation", "Renal ultrasound", "Assess for AV fistula placement", "Dietitian consult for renal diet"], "created_at": now},
    ]
    await db.recommendations.insert_many(recommendations_data)

    # Create clinical timeline entries
    timeline_data = []
    for p in patients_data:
        pid = p["patient_id"]
        timeline_data.append({
            "patient_id": pid, "timestamp": datetime.fromisoformat(p["admission_date"]),
            "event_type": "admission", "title": "Patient Admitted",
            "description": f"Admitted to {p['department']}. Attending: {p['attending_physician']}. Room: {p.get('room_number', 'TBD')}",
            "category": "workflow", "source": "system"
        })

    timeline_data.extend([
        {"patient_id": "P-1001", "timestamp": now - timedelta(days=2, hours=20), "event_type": "procedure", "title": "Cardiac Catheterization", "description": "Emergent PCI with DES to LAD. Successful reperfusion.", "category": "procedure", "source": "Dr. Anita Sharma"},
        {"patient_id": "P-1001", "timestamp": now - timedelta(days=2, hours=18), "event_type": "medication", "title": "Started Dual Antiplatelet Therapy", "description": "Aspirin 81mg + Clopidogrel 75mg initiated post-PCI", "category": "medication", "source": "Dr. Anita Sharma"},
        {"patient_id": "P-1004", "timestamp": now - timedelta(hours=20), "event_type": "assessment", "title": "Initial Assessment", "description": "Elderly female with COPD exacerbation, AF, and heart failure. Started on IV antibiotics and diuretics.", "severity": "warning", "category": "assessment", "source": "Dr. Suresh Nair"},
        {"patient_id": "P-1004", "timestamp": now - timedelta(hours=8), "event_type": "escalation", "title": "Clinical Deterioration", "description": "Increasing confusion, rising temperature, and tachycardia. Possible sepsis developing. Escalated to ICU.", "severity": "critical", "category": "workflow", "source": "Nurse Sarah"},
        {"patient_id": "P-1005", "timestamp": now - timedelta(hours=11), "event_type": "imaging", "title": "CT Scan - Trauma Series", "description": "CT pelvis/femur: Comminuted fracture right femoral shaft. No intra-abdominal injury.", "category": "imaging", "source": "Radiology"},
        {"patient_id": "P-1005", "timestamp": now - timedelta(hours=9), "event_type": "consultation", "title": "Orthopedic Consultation", "description": "Surgical fixation with IM nail planned for tomorrow AM.", "category": "consultation", "source": "Dr. Kavita Menon"},
    ])
    await db.clinical_timeline.insert_many(timeline_data)

    return {
        "message": "✅ Demo data seeded successfully!",
        "data": {
            "patients": len(patients_data),
            "vitals_records": len(vitals_records),
            "medications": len(medications_data),
            "lab_results": len(lab_results_data),
            "alerts": len(alerts_data),
            "recommendations": len(recommendations_data),
            "timeline_entries": len(timeline_data),
        }
    }
