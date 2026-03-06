/**
 * Clinical Guardian – Hardcoded realistic dummy data
 * Used as fallback / default data so the UI always looks populated.
 */

import type {
  Patient,
  VitalSigns,
  Medication,
  LabResult,
  ClinicalAlert,
  ClinicalRecommendation,
  WorkflowEvent,
  ClinicalTimelineEvent,
  HospitalMetrics,
  DashboardStats,
} from '@/types/clinical';

/* ------------------------------------------------------------------ */
/*  Helpers                                                           */
/* ------------------------------------------------------------------ */
const hoursAgo = (h: number) => new Date(Date.now() - h * 3600_000).toISOString();
const daysAgo = (d: number) => new Date(Date.now() - d * 86_400_000).toISOString();

/* ------------------------------------------------------------------ */
/*  PATIENTS                                                          */
/* ------------------------------------------------------------------ */
export const dummyPatients: Patient[] = [
  {
    _id: '1',
    mrn: 'P-1001',
    first_name: 'Rajesh',
    last_name: 'Kumar',
    date_of_birth: '1958-03-15',
    gender: 'male',
    blood_type: 'B+',
    phone: '+91-9876543210',
    allergies: ['Penicillin', 'Sulfa'],
    conditions: ['Essential Hypertension', 'Type 2 Diabetes', 'Coronary Artery Disease'],
    status: 'critical',
    department: 'Cardiology',
    room_number: 'ICU-204',
    attending_physician: 'Dr. Anita Sharma',
    admission_date: daysAgo(3),
    created_at: daysAgo(3),
    updated_at: hoursAgo(1),
  },
  {
    _id: '2',
    mrn: 'P-1002',
    first_name: 'Priya',
    last_name: 'Patel',
    date_of_birth: '1985-07-22',
    gender: 'female',
    blood_type: 'O+',
    allergies: ['Aspirin'],
    conditions: ['Pneumonia', 'COPD'],
    status: 'active',
    department: 'Pulmonology',
    room_number: 'W-312',
    attending_physician: 'Dr. Vikram Reddy',
    admission_date: daysAgo(2),
    created_at: daysAgo(2),
    updated_at: hoursAgo(2),
  },
  {
    _id: '3',
    mrn: 'P-1003',
    first_name: 'Mohammed',
    last_name: 'Ali',
    date_of_birth: '1972-11-08',
    gender: 'male',
    blood_type: 'A-',
    allergies: [],
    conditions: ['CKD Stage 3', 'Hypertension', 'Type 2 Diabetes with Hyperglycemia'],
    status: 'active',
    department: 'Nephrology',
    room_number: 'W-105',
    attending_physician: 'Dr. Meera Iyer',
    admission_date: daysAgo(5),
    created_at: daysAgo(5),
    updated_at: hoursAgo(4),
  },
  {
    _id: '4',
    mrn: 'P-1004',
    first_name: 'Lakshmi',
    last_name: 'Devi',
    date_of_birth: '1945-02-28',
    gender: 'female',
    blood_type: 'AB+',
    allergies: ['Codeine', 'Latex'],
    conditions: ['Atrial Fibrillation', 'Heart Failure', 'COPD'],
    status: 'critical',
    department: 'Internal Medicine',
    room_number: 'ICU-107',
    attending_physician: 'Dr. Suresh Nair',
    admission_date: daysAgo(1),
    created_at: daysAgo(1),
    updated_at: hoursAgo(1),
  },
  {
    _id: '5',
    mrn: 'P-1005',
    first_name: 'Arjun',
    last_name: 'Singh',
    date_of_birth: '1990-09-14',
    gender: 'male',
    blood_type: 'O-',
    allergies: [],
    conditions: ['Fracture of right femur', 'Traumatic Shock'],
    status: 'active',
    department: 'Orthopedics',
    room_number: 'S-205',
    attending_physician: 'Dr. Kavita Menon',
    admission_date: hoursAgo(12),
    created_at: hoursAgo(12),
    updated_at: hoursAgo(1),
  },
  {
    _id: '6',
    mrn: 'P-1006',
    first_name: 'Ananya',
    last_name: 'Krishnan',
    date_of_birth: '2001-04-10',
    gender: 'female',
    blood_type: 'A+',
    allergies: ['Ibuprofen'],
    conditions: ['Acute Appendicitis'],
    status: 'stable',
    department: 'General Surgery',
    room_number: 'S-110',
    attending_physician: 'Dr. Ramesh Gupta',
    admission_date: hoursAgo(8),
    created_at: hoursAgo(8),
    updated_at: hoursAgo(2),
  },
  {
    _id: '7',
    mrn: 'P-1007',
    first_name: 'Suresh',
    last_name: 'Narayanan',
    date_of_birth: '1965-12-02',
    gender: 'male',
    blood_type: 'B-',
    allergies: [],
    conditions: ['Acute Stroke', 'Hypertension'],
    status: 'critical',
    department: 'Neurology',
    room_number: 'ICU-301',
    attending_physician: 'Dr. Divya Thomas',
    admission_date: hoursAgo(6),
    created_at: hoursAgo(6),
    updated_at: hoursAgo(1),
  },
  {
    _id: '8',
    mrn: 'P-1008',
    first_name: 'Deepa',
    last_name: 'Venkatesh',
    date_of_birth: '1978-06-18',
    gender: 'female',
    blood_type: 'O+',
    allergies: ['Amoxicillin'],
    conditions: ['Gestational Diabetes', 'Pre-eclampsia'],
    status: 'under_observation',
    department: 'Obstetrics',
    room_number: 'L-208',
    attending_physician: 'Dr. Pallavi Rao',
    admission_date: daysAgo(1),
    created_at: daysAgo(1),
    updated_at: hoursAgo(3),
  },
];

/* ------------------------------------------------------------------ */
/*  VITALS  (latest snapshot per patient)                              */
/* ------------------------------------------------------------------ */
export const dummyVitals: Record<string, VitalSigns> = {
  'P-1001': {
    patient_id: 'P-1001',
    heart_rate: 102,
    systolic_bp: 165,
    diastolic_bp: 95,
    temperature: 37.4,
    respiratory_rate: 22,
    oxygen_saturation: 94,
    blood_glucose: 215,
    pain_level: 5,
    status: 'warning',
    recorded_at: hoursAgo(0.5),
  },
  'P-1002': {
    patient_id: 'P-1002',
    heart_rate: 98,
    systolic_bp: 120,
    diastolic_bp: 78,
    temperature: 38.9,
    respiratory_rate: 26,
    oxygen_saturation: 91,
    blood_glucose: 105,
    pain_level: 3,
    status: 'warning',
    recorded_at: hoursAgo(0.5),
  },
  'P-1003': {
    patient_id: 'P-1003',
    heart_rate: 80,
    systolic_bp: 155,
    diastolic_bp: 92,
    temperature: 36.8,
    respiratory_rate: 17,
    oxygen_saturation: 97,
    blood_glucose: 245,
    status: 'warning',
    recorded_at: hoursAgo(1),
  },
  'P-1004': {
    patient_id: 'P-1004',
    heart_rate: 118,
    systolic_bp: 92,
    diastolic_bp: 58,
    temperature: 39.2,
    respiratory_rate: 28,
    oxygen_saturation: 90,
    blood_glucose: 110,
    pain_level: 7,
    status: 'critical',
    recorded_at: hoursAgo(0.25),
  },
  'P-1005': {
    patient_id: 'P-1005',
    heart_rate: 105,
    systolic_bp: 108,
    diastolic_bp: 68,
    temperature: 37.1,
    respiratory_rate: 20,
    oxygen_saturation: 96,
    pain_level: 8,
    status: 'warning',
    recorded_at: hoursAgo(0.5),
  },
  'P-1006': {
    patient_id: 'P-1006',
    heart_rate: 88,
    systolic_bp: 118,
    diastolic_bp: 74,
    temperature: 37.6,
    respiratory_rate: 18,
    oxygen_saturation: 98,
    pain_level: 6,
    status: 'normal',
    recorded_at: hoursAgo(1),
  },
  'P-1007': {
    patient_id: 'P-1007',
    heart_rate: 95,
    systolic_bp: 188,
    diastolic_bp: 105,
    temperature: 37.0,
    respiratory_rate: 19,
    oxygen_saturation: 95,
    pain_level: 4,
    status: 'critical',
    recorded_at: hoursAgo(0.25),
  },
  'P-1008': {
    patient_id: 'P-1008',
    heart_rate: 92,
    systolic_bp: 148,
    diastolic_bp: 96,
    temperature: 36.9,
    respiratory_rate: 18,
    oxygen_saturation: 97,
    blood_glucose: 162,
    status: 'warning',
    recorded_at: hoursAgo(1),
  },
};

/* ------------------------------------------------------------------ */
/*  MEDICATIONS                                                       */
/* ------------------------------------------------------------------ */
export const dummyMedications: Record<string, Medication[]> = {
  'P-1001': [
    { _id: 'm1', patient_id: 'P-1001', name: 'Metoprolol', generic_name: 'Metoprolol Succinate', dosage: '50 mg', route: 'oral', frequency: 'BID', start_date: daysAgo(3), prescribing_physician: 'Dr. Anita Sharma', status: 'active', category: 'Beta-blocker', warnings: ['Monitor HR < 60'] },
    { _id: 'm2', patient_id: 'P-1001', name: 'Aspirin', generic_name: 'Acetylsalicylic acid', dosage: '81 mg', route: 'oral', frequency: 'OD', start_date: daysAgo(3), prescribing_physician: 'Dr. Anita Sharma', status: 'active', category: 'Antiplatelet' },
    { _id: 'm3', patient_id: 'P-1001', name: 'Atorvastatin', generic_name: 'Atorvastatin Calcium', dosage: '80 mg', route: 'oral', frequency: 'OD', start_date: daysAgo(3), prescribing_physician: 'Dr. Anita Sharma', status: 'active', category: 'Statin' },
    { _id: 'm4', patient_id: 'P-1001', name: 'Metformin', generic_name: 'Metformin HCl', dosage: '500 mg', route: 'oral', frequency: 'BID', start_date: daysAgo(90), prescribing_physician: 'Dr. Anita Sharma', status: 'active', category: 'Antidiabetic' },
    { _id: 'm5', patient_id: 'P-1001', name: 'Lisinopril', dosage: '10 mg', route: 'oral', frequency: 'OD', start_date: daysAgo(3), prescribing_physician: 'Dr. Anita Sharma', status: 'active', category: 'ACE Inhibitor' },
  ],
  'P-1002': [
    { _id: 'm6', patient_id: 'P-1002', name: 'Azithromycin', dosage: '500 mg', route: 'IV', frequency: 'OD', start_date: daysAgo(2), prescribing_physician: 'Dr. Vikram Reddy', status: 'active', category: 'Antibiotic' },
    { _id: 'm7', patient_id: 'P-1002', name: 'Salbutamol', dosage: '2.5 mg', route: 'nebulizer', frequency: 'Q4H PRN', start_date: daysAgo(2), prescribing_physician: 'Dr. Vikram Reddy', status: 'active', category: 'Bronchodilator' },
    { _id: 'm8', patient_id: 'P-1002', name: 'Prednisolone', dosage: '40 mg', route: 'oral', frequency: 'OD', start_date: daysAgo(2), prescribing_physician: 'Dr. Vikram Reddy', status: 'active', category: 'Corticosteroid' },
  ],
  'P-1003': [
    { _id: 'm9', patient_id: 'P-1003', name: 'Losartan', dosage: '50 mg', route: 'oral', frequency: 'OD', start_date: daysAgo(30), prescribing_physician: 'Dr. Meera Iyer', status: 'active', category: 'ARB' },
    { _id: 'm10', patient_id: 'P-1003', name: 'Insulin Glargine', dosage: '20 units', route: 'subcutaneous', frequency: 'OD at bedtime', start_date: daysAgo(60), prescribing_physician: 'Dr. Meera Iyer', status: 'active', category: 'Insulin' },
    { _id: 'm11', patient_id: 'P-1003', name: 'Calcium Carbonate', dosage: '500 mg', route: 'oral', frequency: 'TID', start_date: daysAgo(30), prescribing_physician: 'Dr. Meera Iyer', status: 'active', category: 'Phosphate binder' },
  ],
  'P-1004': [
    { _id: 'm12', patient_id: 'P-1004', name: 'Warfarin', generic_name: 'Warfarin Sodium', dosage: '5 mg', route: 'oral', frequency: 'OD', start_date: daysAgo(180), prescribing_physician: 'Dr. Suresh Nair', status: 'active', category: 'Anticoagulant', warnings: ['Monitor INR 2-3'] },
    { _id: 'm13', patient_id: 'P-1004', name: 'Digoxin', dosage: '0.125 mg', route: 'oral', frequency: 'OD', start_date: daysAgo(90), prescribing_physician: 'Dr. Suresh Nair', status: 'active', category: 'Cardiac glycoside' },
    { _id: 'm14', patient_id: 'P-1004', name: 'Furosemide', dosage: '40 mg', route: 'IV', frequency: 'BID', start_date: daysAgo(1), prescribing_physician: 'Dr. Suresh Nair', status: 'active', category: 'Loop diuretic' },
    { _id: 'm15', patient_id: 'P-1004', name: 'Ceftriaxone', dosage: '2 g', route: 'IV', frequency: 'OD', start_date: daysAgo(1), prescribing_physician: 'Dr. Suresh Nair', status: 'active', category: 'Antibiotic' },
  ],
  'P-1005': [
    { _id: 'm16', patient_id: 'P-1005', name: 'Morphine', dosage: '4 mg', route: 'IV', frequency: 'Q4H PRN', start_date: hoursAgo(10), prescribing_physician: 'Dr. Kavita Menon', status: 'active', category: 'Opioid analgesic', warnings: ['Respiratory depression risk', 'Sedation monitoring'] },
    { _id: 'm17', patient_id: 'P-1005', name: 'Cefazolin', dosage: '2 g', route: 'IV', frequency: 'Q8H', start_date: hoursAgo(10), prescribing_physician: 'Dr. Kavita Menon', status: 'active', category: 'Antibiotic' },
    { _id: 'm18', patient_id: 'P-1005', name: 'Enoxaparin', dosage: '40 mg', route: 'subcutaneous', frequency: 'OD', start_date: hoursAgo(6), prescribing_physician: 'Dr. Kavita Menon', status: 'active', category: 'Anticoagulant' },
  ],
};

/* ------------------------------------------------------------------ */
/*  LAB RESULTS                                                       */
/* ------------------------------------------------------------------ */
export const dummyLabs: Record<string, LabResult[]> = {
  'P-1001': [
    { _id: 'l1', patient_id: 'P-1001', test_name: 'Troponin', category: 'cardiac', value: 0.15, unit: 'ng/mL', reference_min: 0, reference_max: 0.04, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(6) },
    { _id: 'l2', patient_id: 'P-1001', test_name: 'BNP', category: 'cardiac', value: 245, unit: 'pg/mL', reference_min: 0, reference_max: 100, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(6) },
    { _id: 'l3', patient_id: 'P-1001', test_name: 'Glucose', category: 'chemistry', value: 210, unit: 'mg/dL', reference_min: 70, reference_max: 100, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(4) },
    { _id: 'l4', patient_id: 'P-1001', test_name: 'HbA1c', category: 'endocrine', value: 8.2, unit: '%', reference_min: 4.0, reference_max: 5.6, status: 'abnormal', is_abnormal: true, created_at: daysAgo(1) },
    { _id: 'l5', patient_id: 'P-1001', test_name: 'Creatinine', category: 'chemistry', value: 1.1, unit: 'mg/dL', reference_min: 0.6, reference_max: 1.2, status: 'normal', is_abnormal: false, created_at: hoursAgo(12) },
    { _id: 'l6', patient_id: 'P-1001', test_name: 'Potassium', category: 'chemistry', value: 4.8, unit: 'mEq/L', reference_min: 3.5, reference_max: 5.0, status: 'normal', is_abnormal: false, created_at: hoursAgo(12) },
    { _id: 'l7', patient_id: 'P-1001', test_name: 'Hemoglobin', category: 'hematology', value: 11.5, unit: 'g/dL', reference_min: 12.0, reference_max: 17.5, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(12) },
  ],
  'P-1002': [
    { _id: 'l8', patient_id: 'P-1002', test_name: 'WBC', category: 'hematology', value: 15.8, unit: 'x10^9/L', reference_min: 4.5, reference_max: 11.0, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(8) },
    { _id: 'l9', patient_id: 'P-1002', test_name: 'CRP', category: 'chemistry', value: 85.0, unit: 'mg/L', reference_min: 0, reference_max: 10, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(8) },
    { _id: 'l10', patient_id: 'P-1002', test_name: 'Procalcitonin', category: 'chemistry', value: 1.2, unit: 'ng/mL', reference_min: 0, reference_max: 0.1, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(8) },
    { _id: 'l11', patient_id: 'P-1002', test_name: 'Lactate', category: 'chemistry', value: 2.8, unit: 'mmol/L', reference_min: 0.5, reference_max: 2.0, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(4) },
  ],
  'P-1003': [
    { _id: 'l12', patient_id: 'P-1003', test_name: 'Creatinine', category: 'chemistry', value: 3.2, unit: 'mg/dL', reference_min: 0.6, reference_max: 1.2, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(12) },
    { _id: 'l13', patient_id: 'P-1003', test_name: 'BUN', category: 'chemistry', value: 45, unit: 'mg/dL', reference_min: 7, reference_max: 20, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(12) },
    { _id: 'l14', patient_id: 'P-1003', test_name: 'Potassium', category: 'chemistry', value: 5.8, unit: 'mEq/L', reference_min: 3.5, reference_max: 5.0, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(6) },
    { _id: 'l15', patient_id: 'P-1003', test_name: 'Hemoglobin', category: 'hematology', value: 9.5, unit: 'g/dL', reference_min: 12.0, reference_max: 17.5, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(12) },
    { _id: 'l16', patient_id: 'P-1003', test_name: 'Calcium', category: 'chemistry', value: 7.8, unit: 'mg/dL', reference_min: 8.5, reference_max: 10.5, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(12) },
    { _id: 'l17', patient_id: 'P-1003', test_name: 'HbA1c', category: 'endocrine', value: 9.1, unit: '%', reference_min: 4.0, reference_max: 5.6, status: 'abnormal', is_abnormal: true, created_at: daysAgo(2) },
  ],
  'P-1004': [
    { _id: 'l18', patient_id: 'P-1004', test_name: 'WBC', category: 'hematology', value: 18.5, unit: 'x10^9/L', reference_min: 4.5, reference_max: 11.0, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(4) },
    { _id: 'l19', patient_id: 'P-1004', test_name: 'Lactate', category: 'chemistry', value: 4.2, unit: 'mmol/L', reference_min: 0.5, reference_max: 2.0, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(2) },
    { _id: 'l20', patient_id: 'P-1004', test_name: 'Procalcitonin', category: 'chemistry', value: 3.5, unit: 'ng/mL', reference_min: 0, reference_max: 0.1, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(4) },
    { _id: 'l21', patient_id: 'P-1004', test_name: 'CRP', category: 'chemistry', value: 120.0, unit: 'mg/L', reference_min: 0, reference_max: 10, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(4) },
    { _id: 'l22', patient_id: 'P-1004', test_name: 'INR', category: 'coagulation', value: 2.8, unit: '', reference_min: 0.8, reference_max: 1.1, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(6) },
    { _id: 'l23', patient_id: 'P-1004', test_name: 'Creatinine', category: 'chemistry', value: 1.8, unit: 'mg/dL', reference_min: 0.6, reference_max: 1.2, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(6) },
  ],
  'P-1005': [
    { _id: 'l24', patient_id: 'P-1005', test_name: 'Hemoglobin', category: 'hematology', value: 10.2, unit: 'g/dL', reference_min: 12.0, reference_max: 17.5, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(8) },
    { _id: 'l25', patient_id: 'P-1005', test_name: 'Hematocrit', category: 'hematology', value: 31.0, unit: '%', reference_min: 36, reference_max: 54, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(8) },
    { _id: 'l26', patient_id: 'P-1005', test_name: 'Lactate', category: 'chemistry', value: 3.1, unit: 'mmol/L', reference_min: 0.5, reference_max: 2.0, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(6) },
    { _id: 'l27', patient_id: 'P-1005', test_name: 'D-Dimer', category: 'coagulation', value: 1200, unit: 'ng/mL', reference_min: 0, reference_max: 500, status: 'abnormal', is_abnormal: true, created_at: hoursAgo(6) },
  ],
};

/* ------------------------------------------------------------------ */
/*  CLINICAL ALERTS                                                   */
/* ------------------------------------------------------------------ */
export const dummyAlerts: ClinicalAlert[] = [
  {
    _id: 'a1',
    patient_id: 'P-1004',
    patient_name: 'Lakshmi Devi',
    severity: 'critical',
    category: 'sepsis_risk',
    title: '🔴 HIGH Sepsis Risk Detected',
    message: 'qSOFA: 2/3, SIRS: 3/4. Lactate 4.2 mmol/L. Immediate sepsis bundle required.',
    source: 'sepsis_detection_engine',
    acknowledged: false,
    auto_generated: true,
    related_data: { qsofa_score: 2, sirs_score: 3, lactate: 4.2 },
    created_at: hoursAgo(1),
  },
  {
    _id: 'a2',
    patient_id: 'P-1001',
    patient_name: 'Rajesh Kumar',
    severity: 'critical',
    category: 'lab_result',
    title: '🚨 Elevated Troponin',
    message: 'Troponin 0.15 ng/mL (Normal <0.04). Ongoing myocardial injury.',
    source: 'lab_analysis_engine',
    acknowledged: false,
    auto_generated: true,
    created_at: hoursAgo(6),
  },
  {
    _id: 'a3',
    patient_id: 'P-1003',
    patient_name: 'Mohammed Ali',
    severity: 'critical',
    category: 'lab_result',
    title: '🚨 Critical Potassium Level',
    message: 'Potassium 5.8 mEq/L — dangerously elevated in CKD patient. ECG recommended.',
    source: 'lab_analysis_engine',
    acknowledged: false,
    auto_generated: true,
    created_at: hoursAgo(5),
  },
  {
    _id: 'a4',
    patient_id: 'P-1007',
    patient_name: 'Suresh Narayanan',
    severity: 'critical',
    category: 'vital_sign',
    title: '🚨 Hypertensive Crisis',
    message: 'Systolic BP 188 mmHg. Immediate targeted BP reduction required for stroke patient.',
    source: 'vital_sign_monitor',
    acknowledged: false,
    auto_generated: true,
    created_at: hoursAgo(0.5),
  },
  {
    _id: 'a5',
    patient_id: 'P-1002',
    patient_name: 'Priya Patel',
    severity: 'high',
    category: 'sepsis_risk',
    title: '🟡 Moderate Sepsis Risk',
    message: 'qSOFA: 1/3, SIRS: 3/4. Elevated WBC, CRP, Procalcitonin.',
    source: 'sepsis_detection_engine',
    acknowledged: false,
    auto_generated: true,
    created_at: hoursAgo(3),
  },
  {
    _id: 'a6',
    patient_id: 'P-1001',
    patient_name: 'Rajesh Kumar',
    severity: 'medium',
    category: 'lab_result',
    title: '⚠️ Persistent Hyperglycemia',
    message: 'Blood glucose >200 mg/dL. HbA1c 8.2% — poor glycemic control.',
    source: 'lab_analysis_engine',
    acknowledged: false,
    auto_generated: true,
    created_at: hoursAgo(4),
  },
  {
    _id: 'a7',
    patient_id: 'P-1004',
    patient_name: 'Lakshmi Devi',
    severity: 'medium',
    category: 'fall_risk',
    title: '⚠️ Fall Risk — Elderly Patient',
    message: '81-year-old with altered consciousness, anticoagulation, and fall history x2.',
    source: 'risk_calculator',
    acknowledged: false,
    auto_generated: true,
    created_at: hoursAgo(2),
  },
  {
    _id: 'a8',
    patient_id: 'P-1005',
    patient_name: 'Arjun Singh',
    severity: 'medium',
    category: 'deterioration',
    title: '⚠️ Post-Trauma Lactate Elevation',
    message: 'Lactate 3.1 mmol/L — tissue hypoperfusion post-MVA.',
    source: 'lab_analysis_engine',
    acknowledged: false,
    auto_generated: true,
    created_at: hoursAgo(5),
  },
  {
    _id: 'a9',
    patient_id: 'P-1008',
    patient_name: 'Deepa Venkatesh',
    severity: 'high',
    category: 'vital_sign',
    title: '⚠️ Pre-eclampsia Warning',
    message: 'BP 148/96 mmHg with gestational diabetes. Monitor for proteinuria and symptoms.',
    source: 'vital_sign_monitor',
    acknowledged: false,
    auto_generated: true,
    created_at: hoursAgo(1.5),
  },
  {
    _id: 'a10',
    patient_id: 'P-1004',
    patient_name: 'Lakshmi Devi',
    severity: 'info',
    category: 'medication',
    title: 'Drug Interaction: Warfarin + Ceftriaxone',
    message: 'Ceftriaxone may increase INR when combined with Warfarin. Current INR 2.8.',
    source: 'drug_interaction_engine',
    acknowledged: true,
    acknowledged_by: 'Dr. Suresh Nair',
    acknowledged_at: hoursAgo(1),
    auto_generated: true,
    created_at: hoursAgo(6),
  },
];

/* ------------------------------------------------------------------ */
/*  RECOMMENDATIONS                                                   */
/* ------------------------------------------------------------------ */
export const dummyRecommendations: Record<string, ClinicalRecommendation[]> = {
  'P-1001': [
    { _id: 'r1', patient_id: 'P-1001', type: 'medication', priority: 'high', title: 'Adjust Insulin Regimen', description: 'HbA1c 8.2% and persistent hyperglycemia suggest inadequate control. Consider basal-bolus insulin.', rationale: 'HbA1c >7% per ADA guidelines requires intensification.', evidence_level: 'Level A', source: 'rule_engine', actions: ['Endocrinology consult', 'Switch to basal-bolus insulin', 'Continuous glucose monitoring'], created_at: hoursAgo(1) },
    { _id: 'r2', patient_id: 'P-1001', type: 'referral', priority: 'medium', title: 'Cardiac Rehabilitation Referral', description: 'Post-MI patient would benefit from structured cardiac rehab.', rationale: 'ACC/AHA Class I recommendation for post-MI patients.', source: 'rule_engine', actions: ['Refer to cardiac rehab', 'Exercise stress test before discharge'], created_at: hoursAgo(1) },
  ],
  'P-1002': [
    { _id: 'r3', patient_id: 'P-1002', type: 'medication', priority: 'high', title: 'Escalate Antibiotic Therapy', description: 'Rising inflammatory markers despite 48h antibiotics. Broaden coverage.', rationale: 'WBC 15.8, CRP 85, Procalcitonin 1.2 despite treatment.', source: 'rule_engine', actions: ['Blood cultures before change', 'Consider Piperacillin-Tazobactam'], created_at: hoursAgo(1) },
  ],
  'P-1003': [
    { _id: 'r4', patient_id: 'P-1003', type: 'referral', priority: 'high', title: 'Nephrology Consultation', description: 'Progressive CKD with hyperkalemia. Assess dialysis preparation.', rationale: 'Creatinine 3.2, K⁺ 5.8, declining renal function.', source: 'rule_engine', actions: ['Formal GFR calculation', 'Renal ultrasound', 'AV fistula assessment', 'Dietitian consult'], created_at: hoursAgo(1) },
  ],
  'P-1004': [
    { _id: 'r5', patient_id: 'P-1004', type: 'procedure', priority: 'urgent', title: 'Initiate Sepsis Protocol', description: 'HIGH sepsis risk. Immediate hour-1 bundle required.', rationale: 'qSOFA ≥2, Lactate >4, Procalcitonin >2', source: 'rule_engine', actions: ['Blood cultures x2 before antibiotics', 'Broad-spectrum IV antibiotics within 1 hour', '30 mL/kg crystalloid bolus', 'Vasopressors if MAP <65', 'Hourly UOP monitoring'], created_at: hoursAgo(0.5) },
  ],
  'P-1007': [
    { _id: 'r6', patient_id: 'P-1007', type: 'medication', priority: 'urgent', title: 'Aggressive BP Management', description: 'BP 188/105. Target reduction of 15% within first hour for acute stroke.', rationale: 'AHA/ASA Stroke Guidelines 2019', source: 'rule_engine', actions: ['IV Nicardipine infusion', 'Continuous neuro-monitoring', 'Repeat CT in 24h'], created_at: hoursAgo(0.25) },
  ],
};

/* ------------------------------------------------------------------ */
/*  CLINICAL TIMELINE                                                 */
/* ------------------------------------------------------------------ */
export const dummyTimeline: Record<string, ClinicalTimelineEvent[]> = {
  'P-1001': [
    { _id: 't1', patient_id: 'P-1001', event_type: 'admission', title: 'Patient Admitted', description: 'Admitted to Cardiology ICU-204. Attending: Dr. Anita Sharma.', department: 'Cardiology', timestamp: daysAgo(3) },
    { _id: 't2', patient_id: 'P-1001', event_type: 'procedure', title: 'Cardiac Catheterization', description: 'Emergent PCI with DES to LAD. Successful reperfusion.', provider: 'Dr. Anita Sharma', timestamp: new Date(Date.now() - 2.8 * 86_400_000).toISOString() },
    { _id: 't3', patient_id: 'P-1001', event_type: 'medication', title: 'Dual Antiplatelet Started', description: 'Aspirin 81 mg + Clopidogrel 75 mg post-PCI.', provider: 'Dr. Anita Sharma', timestamp: new Date(Date.now() - 2.75 * 86_400_000).toISOString() },
    { _id: 't4', patient_id: 'P-1001', event_type: 'lab_result', title: 'Troponin Elevated', description: 'Troponin 0.15 ng/mL (↑). Serial monitoring ordered.', timestamp: hoursAgo(6) },
    { _id: 't5', patient_id: 'P-1001', event_type: 'assessment', title: 'Endocrinology Consult', description: 'HbA1c 8.2% — insulin regimen adjustment recommended.', provider: 'Dr. Srinivas', timestamp: hoursAgo(3) },
  ],
  'P-1004': [
    { _id: 't6', patient_id: 'P-1004', event_type: 'admission', title: 'Patient Admitted', description: 'Admitted to Internal Medicine with COPD exacerbation + HF decompensation.', department: 'Internal Medicine', timestamp: daysAgo(1) },
    { _id: 't7', patient_id: 'P-1004', event_type: 'assessment', title: 'Initial Assessment', description: 'Elderly female with AF, HF, COPD exacerbation. Started IV antibiotics and diuretics.', provider: 'Dr. Suresh Nair', timestamp: hoursAgo(20) },
    { _id: 't8', patient_id: 'P-1004', event_type: 'escalation', title: 'Clinical Deterioration', description: 'Increasing confusion, rising temperature, tachycardia. Possible sepsis — escalated to ICU.', provider: 'Nurse Sarah', timestamp: hoursAgo(8) },
    { _id: 't9', patient_id: 'P-1004', event_type: 'lab_result', title: 'Lactate Critically Elevated', description: 'Lactate 4.2 mmol/L. qSOFA 2/3. Sepsis bundle triggered.', timestamp: hoursAgo(2) },
  ],
  'P-1005': [
    { _id: 't10', patient_id: 'P-1005', event_type: 'admission', title: 'Trauma Admission', description: 'MVA victim. Admitted to Orthopedics for right femur fracture.', department: 'Orthopedics', timestamp: hoursAgo(12) },
    { _id: 't11', patient_id: 'P-1005', event_type: 'imaging', title: 'CT Scan — Trauma Series', description: 'CT pelvis/femur: comminuted fracture right femoral shaft. No intra-abdominal injury.', provider: 'Radiology', timestamp: hoursAgo(11) },
    { _id: 't12', patient_id: 'P-1005', event_type: 'consultation', title: 'Orthopedic Consultation', description: 'Surgical fixation with IM nail planned for tomorrow AM.', provider: 'Dr. Kavita Menon', timestamp: hoursAgo(9) },
  ],
  'P-1007': [
    { _id: 't13', patient_id: 'P-1007', event_type: 'admission', title: 'Stroke Admission', description: 'Acute ischemic stroke. Admitted to Neuro-ICU.', department: 'Neurology', timestamp: hoursAgo(6) },
    { _id: 't14', patient_id: 'P-1007', event_type: 'imaging', title: 'CT Brain — Acute Stroke', description: 'CT angiography: MCA occlusion. IV tPA administered within window.', provider: 'Dr. Divya Thomas', timestamp: hoursAgo(5.5) },
    { _id: 't15', patient_id: 'P-1007', event_type: 'procedure', title: 'IV tPA Administration', description: 'Alteplase 0.9 mg/kg administered. BP monitoring q15min for 2 hours.', provider: 'Dr. Divya Thomas', timestamp: hoursAgo(5) },
  ],
};

/* ------------------------------------------------------------------ */
/*  WORKFLOW EVENTS                                                   */
/* ------------------------------------------------------------------ */
export const dummyWorkflowEvents: WorkflowEvent[] = [
  { _id: 'w1', event_type: 'discharge_planning', title: 'Discharge Planning Review', description: 'Review 3 patients for potential discharge.', department: 'Case Management', status: 'pending', priority: 'medium', scheduled_time: hoursAgo(-2), created_at: hoursAgo(4) },
  { _id: 'w2', patient_id: 'P-1004', event_type: 'lab_order', title: 'Stat Labs — Sepsis Panel', description: 'Repeat lactate, CBC, procalcitonin, blood cultures.', department: 'ICU', status: 'in_progress', priority: 'urgent', created_at: hoursAgo(1) },
  { _id: 'w3', patient_id: 'P-1005', event_type: 'procedure', title: 'OR Scheduling — Femur Fixation', description: 'Intramedullary nail insertion for right femur fracture.', department: 'Orthopedics', assigned_to: 'Dr. Kavita Menon', status: 'scheduled', priority: 'high', scheduled_time: hoursAgo(-14), created_at: hoursAgo(8) },
  { _id: 'w4', patient_id: 'P-1001', event_type: 'assessment', title: 'Cardiology Follow-up', description: 'Post-PCI assessment. Repeat echo and troponin.', department: 'Cardiology', assigned_to: 'Dr. Anita Sharma', status: 'completed', priority: 'high', completed_time: hoursAgo(2), created_at: hoursAgo(6) },
  { _id: 'w5', event_type: 'handoff', title: 'Night Shift Handoff', description: 'ICU and ward handoff briefing for 8 patients.', department: 'Nursing', status: 'scheduled', priority: 'medium', scheduled_time: hoursAgo(-6), created_at: hoursAgo(2) },
  { _id: 'w6', patient_id: 'P-1007', event_type: 'imaging', title: 'Follow-up MRI Brain', description: '24-hour follow-up MRI for acute stroke evaluation.', department: 'Neurology', assigned_to: 'Dr. Divya Thomas', status: 'scheduled', priority: 'high', scheduled_time: hoursAgo(-18), created_at: hoursAgo(5) },
];

/* ------------------------------------------------------------------ */
/*  HOSPITAL METRICS                                                  */
/* ------------------------------------------------------------------ */
export const dummyHospitalMetrics: HospitalMetrics = {
  total_patients: 148,
  bed_occupancy_rate: 87,
  avg_length_of_stay: 4.2,
  er_wait_time: 28,
  active_alerts: 23,
  critical_patients: 12,
  pending_discharges: 6,
  staff_on_duty: 42,
};

/* ------------------------------------------------------------------ */
/*  DASHBOARD STATS                                                   */
/* ------------------------------------------------------------------ */
export const dummyDashboardStats: DashboardStats = {
  total_alerts: 23,
  critical_alerts: 4,
  high_alerts: 6,
  unacknowledged: 18,
  total_recommendations: 12,
  pending_recommendations: 9,
};
