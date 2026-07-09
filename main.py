"""
main.py
-------
This is the API endpoint that Person 1's frontend will eventually call.
Run this with:
    uvicorn main:app --reload

Then test it at:
    http://127.0.0.1:8000/docs   (interactive Swagger UI, auto-generated)

You do NOT need to wait for Person 1's real form to test this - use the
/docs page or test_validation.py to send sample requests right now.
"""

from fastapi import FastAPI
from models import PatientDetails, ValidationResult
from validators import validate_patient

app = FastAPI(title="QueueCare - Patient Validation Service")


@app.post("/validate", response_model=ValidationResult)
def validate_endpoint(data: PatientDetails) -> ValidationResult:
    """
    Receives raw patient details (from Person 1's form) and returns:
    - is_valid: True/False
    - errors: list of human-readable error messages (send back to frontend)
    - cleaned_data: sanitized data ready for Person 3's database, if valid
    """
    return validate_patient(data)


@app.get("/")
def health_check():
    return {"status": "Validation service is running"}
