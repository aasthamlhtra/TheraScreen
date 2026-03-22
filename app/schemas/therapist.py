from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from ..models.therapist import SpecializationEnum


class TherapistBase(BaseModel):
    name: str
    username: str
    email: EmailStr
    license_number: str
    years_of_experience: Optional[int] = None
    specialization: Optional[SpecializationEnum] = None
    bio: Optional[str] = None
    accepts_new_patients: bool = True


class Therapist(TherapistBase):
    id: int
    rating: float
    is_verified: bool
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TherapistCreate(TherapistBase):
    password: str