"""
Clinical Guardian - Shared Utility Functions
"""
from datetime import datetime, timedelta
from typing import Optional


def calculate_age(date_of_birth: str) -> int:
    """Calculate age from date of birth string"""
    dob = datetime.strptime(date_of_birth, "%Y-%m-%d")
    today = datetime.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return age


def format_datetime(dt: Optional[datetime] = None, fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    """Format datetime to string"""
    if dt is None:
        dt = datetime.utcnow()
    return dt.strftime(fmt)


def time_ago(dt: datetime) -> str:
    """Convert datetime to human-readable 'time ago' string"""
    now = datetime.utcnow()
    diff = now - dt

    if diff.total_seconds() < 60:
        return "just now"
    elif diff.total_seconds() < 3600:
        minutes = int(diff.total_seconds() / 60)
        return f"{minutes}m ago"
    elif diff.total_seconds() < 86400:
        hours = int(diff.total_seconds() / 3600)
        return f"{hours}h ago"
    else:
        days = diff.days
        return f"{days}d ago"


def severity_to_number(severity: str) -> int:
    """Convert severity string to numeric value for sorting"""
    mapping = {
        "info": 0,
        "low": 1,
        "medium": 2,
        "high": 3,
        "critical": 4,
        "emergency": 5,
    }
    return mapping.get(severity.lower(), 0)


def bmi_calculator(weight_kg: float, height_cm: float) -> dict:
    """Calculate BMI and category"""
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return {"bmi": round(bmi, 1), "category": category}
