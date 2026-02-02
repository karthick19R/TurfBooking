from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    ForeignKey,
    Float,
    UniqueConstraint,
    Enum
)
from sqlalchemy.orm import relationship
from turfbooking.database import Base
from datetime import datetime
import enum


class SlotStatus(enum.Enum):
    booked = "booked"
    completed = "completed"


class TurfSlots(Base):
    __tablename__ = "turfslots"

    id = Column(Integer, primary_key=True)
    turf_id = Column(Integer, ForeignKey("turfs.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    slot_time = Column(DateTime, nullable=False)
    price = Column(Float, nullable=False)

    status = Column(
        Enum(SlotStatus, name="slot_status_enum"),
        nullable=False,
        default=SlotStatus.booked
    )

    created_at = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("turf_id", "slot_time", name="unique_turf_slot"),
    )

    turf = relationship("Turf", back_populates="slots")
    user = relationship("User", back_populates="bookings")
