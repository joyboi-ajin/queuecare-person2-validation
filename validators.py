"""
validators.py
-------------
This is the heart of your task: Validate Details.

It takes raw patient data (matching the PatientDetails contract) and checks:
1. Format correctness (name, age, gender, phone number)
2. Duplicate patients (same contact number already registered)
3. Sanitization (strip dangerous characters, trim whitespace)

While Person 3's real database isn't ready yet, we simulate it with a
simple in-memory list called MOCK_EXISTING_CONTACTS. Later, this list will
be replaced by a real query to Patient Database (D1).
"""

import re
from models import PatientDetails, ValidationResult

# --- Simulated database of existing contacts (stand-in for D1) ---
# Replace this with a real DB query once Person 3's database is ready.
MOCK_EXISTING_CONTACTS = {"9876543210", "9123456780"}

VALID_GENDERS = {"male", "female", "other"}


def sanitize_text(value: str) -> str:
    """Strip whitespace and remove characters that could break DB queries
    or enable injection attacks (basic sanitization)."""
    if value is None:
        return value
    value = value.strip()
    value = re.sub(r"[;'\"\-\-]", "", value)  # remove risky characters
    return value


def is_valid_phone(contact: str) -> bool:
    """Accepts a 10-digit phone number, optionally with a country code."""
    pattern = r"^(\+?\d{1,3})?\d{10}$"
    return bool(re.match(pattern, contact))


def is_duplicate(contact: str) -> bool:
    """Checks if this contact number already exists (mock DB lookup)."""
    return contact in MOCK_EXISTING_CONTACTS


def validate_patient(data: PatientDetails) -> ValidationResult:
    errors = []

    # 1. Name checks
    name = sanitize_text(data.name)
    if not name or len(name) < 2:
        errors.append("Name must be at least 2 characters long.")

    # 2. Age checks
    if data.age is None or data.age <= 0 or data.age > 120:
        errors.append("Age must be a realistic number between 1 and 120.")

    # 3. Gender checks
    gender = data.gender.strip().lower() if data.gender else ""
    if gender not in VALID_GENDERS:
        errors.append(f"Gender must be one of {VALID_GENDERS}.")

    # 4. Contact / phone number checks
    contact = sanitize_text(data.contact)
    if not is_valid_phone(contact):
        errors.append("Contact number must be a valid 10-digit phone number.")
    elif is_duplicate(contact):
        errors.append("A patient with this contact number is already registered.")

    # 5. Address / reason (optional, just sanitize if present)
    address = sanitize_text(data.address) if data.address else None
    reason = sanitize_text(data.reason_for_visit) if data.reason_for_visit else None

    if errors:
        return ValidationResult(is_valid=False, errors=errors, cleaned_data=None)

    cleaned = PatientDetails(
        name=name,
        age=data.age,
        gender=gender,
        contact=contact,
        address=address,
        reason_for_visit=reason,
    )
    return ValidationResult(is_valid=True, errors=[], cleaned_data=cleaned)
