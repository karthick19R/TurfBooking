from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from turfbooking.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    phone_number = Column(String(20), nullable=False, unique=True)
    email = Column(String(255), nullable=False, unique=True)
    password = Column(String, nullable=False)
    bookings = relationship("TurfSlots", back_populates="user")
