from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from ..models.user import GenderEnum, TherapyTypeEnum


# --- Base schema (shared fields) ---
class UserBase(BaseModel):
    name: str
    username: str
    email: EmailStr
    age: Optional[int] = None
    gender: Optional[GenderEnum] = None
    phone: Optional[str] = None
    bio: Optional[str] = None
    therapy_goals: Optional[str] = None
    preferred_therapy_type: Optional[TherapyTypeEnum] = None


# --- Used when reading a user from DB (includes id, timestamps) ---
class User(UserBase):
    id: int
    is_active: bool
    therapist_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True   # Allows SQLAlchemy model → Pydantic conversion


# --- Used when creating a user (requires password) ---
class UserCreate(UserBase):
    password: str