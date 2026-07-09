"""
test_validation.py
-------------------
Run this directly to test your validation logic completely on your own:
    python test_validation.py

This uses FAKE / DUMMY patient data (as if it came from Person 1's form)
so you never have to wait for the real frontend to be built.
"""

from models import PatientDetails
from validators import validate_patient

# --- Dummy test cases (simulating what Person 1's form might submit) ---
test_cases = [
    # 1. Valid patient
    PatientDetails(name="Ravi Kumar", age=34, gender="male",
                    contact="9998887771", address="Ludhiana", reason_for_visit="Fever"),

    # 2. Invalid age
    PatientDetails(name="Simran Kaur", age=-5, gender="female",
                    contact="9998887772", address="Jagraon"),

    # 3. Invalid phone number
    PatientDetails(name="Aman Singh", age=40, gender="male",
                    contact="12345", address="Moga"),

    # 4. Duplicate contact (already in MOCK_EXISTING_CONTACTS)
    PatientDetails(name="Priya Sharma", age=29, gender="female",
                    contact="9876543210", address="Barnala"),

    # 5. Invalid gender value
    PatientDetails(name="Karan Mehta", age=22, gender="unspecified",
                    contact="9998887773"),

    # 6. Name too short / empty after sanitizing
    PatientDetails(name="A", age=25, gender="male", contact="9998887774"),
]

if __name__ == "__main__":
    for i, patient in enumerate(test_cases, start=1):
        result = validate_patient(patient)
        print(f"\nTest case {i}: {patient.name}")
        print(f"  Valid: {result.is_valid}")
        if result.errors:
            for err in result.errors:
                print(f"  - {err}")
        if result.cleaned_data:
            print(f"  Cleaned data ready to send to Person 3: {result.cleaned_data}")
