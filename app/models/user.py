from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from ..database import Base


# ----------- Enums -----------

class GenderEnum(str, enum.Enum):
    male = "male"
    female = "female"
    non_binary = "non_binary"
    prefer_not_to_say = "prefer_not_to_say"

class TherapyTypeEnum(str, enum.Enum):
    cbt = "CBT"                         # Cognitive Behavioural Therapy
    dbt = "DBT"                         # Dialectical Behaviour Therapy
    psychodynamic = "Psychodynamic"
    mindfulness = "Mindfulness"
    trauma_focused = "Trauma-Focused"
    other = "Other"

class SessionStatusEnum(str, enum.Enum):
    scheduled = "scheduled"
    completed = "completed"
    cancelled = "cancelled"


# ----------- Patient (User) Table -----------

class User(Base):
    __tablename__ = "users"

    id            = Column(Integer, primary_key=True, index=True)
    name          = Column(String, nullable=False)
    username      = Column(String, unique=True, nullable=False, index=True)
    email         = Column(String, unique=True, nullable=False, index=True)
    password      = Column(String, nullable=False)               # bcrypt hash

    # Personal info — useful for therapist matching
    age           = Column(Integer, nullable=True)
    gender        = Column(Enum(GenderEnum), nullable=True)
    phone         = Column(String, nullable=True)
    bio           = Column(Text, nullable=True)                  # Patient's self-description

    # Mental health context
    therapy_goals = Column(Text, nullable=True)                  # "I want to manage anxiety..."
    preferred_therapy_type = Column(Enum(TherapyTypeEnum), nullable=True)

    # Assigned therapist (FK → therapists.id, nullable until assigned)
    therapist_id  = Column(Integer, ForeignKey("therapists.id"), nullable=True)

    # Account metadata
    is_active     = Column(Boolean, default=True)
    created_at    = Column(DateTime, default=datetime.now)
    updated_at    = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    therapist     = relationship("Therapist", back_populates="patients")
    sessions      = relationship("Session", back_populates="patient")