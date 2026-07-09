"""
models.py
---------
This defines the AGREED CONTRACT (data format) between Person 1 (frontend/UI)
and Person 2 (validation). Everyone on the team should agree this shape stays
fixed. If it changes, update this file and tell the whole team.
"""

from pydantic import BaseModel
from typing import Optional


class PatientDetails(BaseModel):
    name: str
    age: int
    gender: str
    contact: str          # phone number as a string, e.g. "9876543210"
    address: Optional[str] = None
    reason_for_visit: Optional[str] = None


class ValidationResult(BaseModel):
    is_valid: bool
    errors: list[str]
    cleaned_data: Optional[PatientDetails] = None
