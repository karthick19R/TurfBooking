from sqlalchemy import Column, Integer, String, Text, Boolean
from sqlalchemy.orm import relationship
from turfbooking.database import Base
class Turf(Base):
    __tablename__ = "turfs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(Text, nullable=False)
    location = Column(Text, nullable=False)
    turf_number = Column(String(20), unique=True, nullable=False)
    is_open = Column(Boolean, default=True)

    slots = relationship(
        "TurfSlots",
        back_populates="turf",
        cascade="all, delete-orphan"
    )
