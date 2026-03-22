from sqlalchemy import Column, Integer, ForeignKey, DateTime, Enum, Text, String
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base
from .user import SessionStatusEnum   # reuse the enum defined in user.py


class Session(Base):
    """
    Represents a therapy session between a patient and a therapist.
    Linked to both the User and Therapist tables via foreign keys.
    """
    __tablename__ = "sessions"

    id              = Column(Integer, primary_key=True, index=True)

    # FK to both tables
    patient_id      = Column(Integer, ForeignKey("users.id"), nullable=False)
    therapist_id    = Column(Integer, ForeignKey("therapists.id"), nullable=False)

    scheduled_at    = Column(DateTime, nullable=False)
    duration_mins   = Column(Integer, default=50)                # Standard therapy hour
    status          = Column(Enum(SessionStatusEnum), default=SessionStatusEnum.scheduled)
    notes           = Column(Text, nullable=True)                # Therapist's session notes
    meeting_link    = Column(String, nullable=True)              # Video call URL

    created_at      = Column(DateTime, default=datetime.now)

    # Relationships
    patient         = relationship("User", back_populates="sessions")
    therapist       = relationship("Therapist", back_populates="sessions")