// Patient types
export interface Patient {
  _id?: string;
  id?: string;
  mrn: string;
  first_name: string;
  last_name: string;
  date_of_birth: string;
  gender: string;
  blood_type?: string;
  phone?: string;
  email?: string;
  address?: string;
  emergency_contact?: EmergencyContact;
  insurance?: Insurance;
  allergies: string[];
  conditions: string[];
  status: PatientStatus;
  department?: string;
  room_number?: string;
  attending_physician?: string;
  admission_date?: string;
  created_at?: string;
  updated_at?: string;
}

export interface EmergencyContact {
  name: string;
  relationship: string;
  phone: string;
}

export interface Insurance {
  provider: string;
  policy_number: string;
  group_number?: string;
}

export type PatientStatus = 'active' | 'critical' | 'stable' | 'discharged' | 'under_observation';

// Vital Signs types
export interface VitalSigns {
  _id?: string;
  id?: string;
  patient_id: string;
  heart_rate?: number;
  systolic_bp?: number;
  diastolic_bp?: number;
  temperature?: number;
  respiratory_rate?: number;
  oxygen_saturation?: number;
  blood_glucose?: number;
  pain_level?: number;
  gcs_score?: number;
  recorded_by?: string;
  notes?: string;
  status?: string;
  recorded_at?: string;
  created_at?: string;
}

export interface VitalTrend {
  timestamp: string;
  heart_rate?: number;
  systolic_bp?: number;
  diastolic_bp?: number;
  temperature?: number;
  respiratory_rate?: number;
  oxygen_saturation?: number;
}

// Medication types
export interface Medication {
  _id?: string;
  id?: string;
  patient_id: string;
  name: string;
  generic_name?: string;
  dosage: string;
  route: string;
  frequency: string;
  start_date: string;
  end_date?: string;
  prescribing_physician: string;
  status: MedicationStatus;
  category?: string;
  warnings?: string[];
  side_effects?: string[];
  interactions?: DrugInteraction[];
  allergy_alerts?: AllergyAlert[];
  notes?: string;
  created_at?: string;
}

export type MedicationStatus = 'active' | 'discontinued' | 'completed' | 'on_hold' | 'pending';

export interface DrugInteraction {
  drug_pair: string[];
  severity: string;
  description: string;
  recommendation: string;
}

export interface AllergyAlert {
  allergen: string;
  reaction: string;
  severity: string;
}

// Lab Results types
export interface LabResult {
  _id?: string;
  id?: string;
  patient_id: string;
  test_name: string;
  category: string;
  value: number;
  unit: string;
  reference_min?: number;
  reference_max?: number;
  status: string;
  is_abnormal: boolean;
  ordered_by?: string;
  notes?: string;
  collected_at?: string;
  resulted_at?: string;
  created_at?: string;
}

// Alert types
export interface ClinicalAlert {
  _id?: string;
  id?: string;
  patient_id: string;
  patient_name?: string;
  severity: AlertSeverity;
  category: string;
  title: string;
  message: string;
  source: string;
  acknowledged: boolean;
  acknowledged_by?: string;
  acknowledged_at?: string;
  auto_generated: boolean;
  related_data?: Record<string, any>;
  created_at?: string;
}

export type AlertSeverity = 'critical' | 'high' | 'medium' | 'low' | 'info';

// Recommendation types
export interface ClinicalRecommendation {
  _id?: string;
  id?: string;
  patient_id: string;
  type: string;
  priority: string;
  title: string;
  description: string;
  rationale: string;
  evidence_level?: string;
  source: string;
  actions?: string[];
  accepted?: boolean;
  accepted_by?: string;
  created_at?: string;
}

// Risk Radar types
export interface RiskRadarData {
  category: string;
  value: number;
  label: string;
  fullMark: number;
}

export interface PatientRiskProfile {
  patient_id: string;
  overall_risk: number;
  risk_level: string;
  risks: RiskRadarData[];
  contributing_factors: string[];
}

// Workflow types
export interface WorkflowEvent {
  _id?: string;
  id?: string;
  patient_id?: string;
  event_type: string;
  title: string;
  description: string;
  department: string;
  assigned_to?: string;
  status: string;
  priority: string;
  scheduled_time?: string;
  completed_time?: string;
  created_at?: string;
}

export interface ClinicalTimelineEvent {
  _id?: string;
  id?: string;
  patient_id: string;
  event_type: string;
  title: string;
  description: string;
  provider?: string;
  department?: string;
  data?: Record<string, any>;
  timestamp: string;
  created_at?: string;
}

export interface HospitalMetrics {
  total_patients: number;
  bed_occupancy_rate: number;
  avg_length_of_stay: number;
  er_wait_time: number;
  active_alerts: number;
  critical_patients: number;
  pending_discharges: number;
  staff_on_duty: number;
}

// Dashboard types
export interface DashboardData {
  patient: Patient;
  latest_vitals: VitalSigns;
  active_alerts: ClinicalAlert[];
  risk_radar: PatientRiskProfile;
  active_medications: Medication[];
  recent_labs: LabResult[];
  recommendations: ClinicalRecommendation[];
}

export interface DashboardStats {
  total_alerts: number;
  critical_alerts: number;
  high_alerts: number;
  unacknowledged: number;
  total_recommendations: number;
  pending_recommendations: number;
}

// API Response types
export interface APIResponse<T = any> {
  success: boolean;
  message: string;
  data: T;
  meta?: {
    total: number;
    page: number;
    page_size: number;
    total_pages: number;
  };
}
