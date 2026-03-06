"""
Clinical Guardian - Shared Constants
"""

# Alert severity levels
ALERT_SEVERITY = {
    "info": {"level": 0, "color": "#3B82F6", "label": "Info"},
    "warning": {"level": 1, "color": "#F59E0B", "label": "Warning"},
    "critical": {"level": 2, "color": "#EF4444", "label": "Critical"},
    "emergency": {"level": 3, "color": "#DC2626", "label": "Emergency"},
}

# Patient status colors
PATIENT_STATUS = {
    "active": {"color": "#10B981", "label": "Active"},
    "critical": {"color": "#EF4444", "label": "Critical"},
    "stable": {"color": "#3B82F6", "label": "Stable"},
    "discharged": {"color": "#6B7280", "label": "Discharged"},
    "under_observation": {"color": "#F59E0B", "label": "Under Observation"},
}

# Vital sign normal ranges (for display)
VITAL_NORMAL_RANGES = {
    "heart_rate": {"min": 60, "max": 100, "unit": "bpm", "label": "Heart Rate"},
    "systolic_bp": {"min": 90, "max": 140, "unit": "mmHg", "label": "Systolic BP"},
    "diastolic_bp": {"min": 60, "max": 90, "unit": "mmHg", "label": "Diastolic BP"},
    "temperature": {"min": 36.1, "max": 37.8, "unit": "°C", "label": "Temperature"},
    "respiratory_rate": {"min": 12, "max": 20, "unit": "/min", "label": "Respiratory Rate"},
    "oxygen_saturation": {"min": 95, "max": 100, "unit": "%", "label": "SpO2"},
    "blood_glucose": {"min": 70, "max": 140, "unit": "mg/dL", "label": "Blood Glucose"},
}

# Risk radar categories
RISK_CATEGORIES = [
    "sepsis_risk",
    "cardiac_risk",
    "fall_risk",
    "readmission_risk",
    "medication_risk",
    "infection_risk",
    "deterioration_risk",
]

# Recommendation priorities
RECOMMENDATION_PRIORITIES = {
    "urgent": {"level": 3, "color": "#DC2626"},
    "high": {"level": 2, "color": "#EF4444"},
    "medium": {"level": 1, "color": "#F59E0B"},
    "low": {"level": 0, "color": "#3B82F6"},
}

# API base URL
API_VERSION = "v1"
API_BASE_PATH = f"/api/{API_VERSION}"
