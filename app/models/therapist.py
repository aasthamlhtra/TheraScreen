from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum, Text, Float
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from ..database import Base


class SpecializationEnum(str, enum.Enum):
    anxiety          = "Anxiety"
    depression       = "Depression"
    trauma_ptsd      = "Trauma & PTSD"
    relationships    = "Relationships"
    addiction        = "Addiction"
    grief            = "Grief"
    ocd              = "OCD"
    eating_disorders = "Eating Disorders"
    general          = "General"


class Therapist(Base):
    __tablename__ = "therapists"

    id                  = Column(Integer, primary_key=True, index=True)
    name                = Column(String, nullable=False)
    username            = Column(String, unique=True, nullable=False, index=True)
    email               = Column(String, unique=True, nullable=False, index=True)
    password            = Column(String, nullable=False)          # bcrypt hash

    # Professional info
    license_number      = Column(String, unique=True, nullable=False)
    years_of_experience = Column(Integer, nullable=True)
    specialization      = Column(Enum(SpecializationEnum), nullable=True)
    bio                 = Column(Text, nullable=True)             # Professional bio
    rating              = Column(Float, default=0.0)              # Avg rating from patients
    is_verified         = Column(Boolean, default=False)          # Admin verifies credentials
    accepts_new_patients = Column(Boolean, default=True)

    # Account metadata
    is_active           = Column(Boolean, default=True)
    created_at          = Column(DateTime, default=datetime.now)
    updated_at          = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships — one therapist has many patients & sessions
    patients            = relationship("User", back_populates="therapist")
    sessions            = relationship("Session", back_populates="therapist")