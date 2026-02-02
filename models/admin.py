from sqlalchemy import Column ,Integer,func,DateTime,String
from turfbooking.database import Base
from datetime import datetime

class Admin(Base):
    __tablename__="admins"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(20),nullable=False)
    phone_number=Column(String(20),nullable=False,unique=True)
    email=Column(String(255),nullable=False,unique=True)
    password = Column(String(255), nullable=False)
    created_at=Column(DateTime(timezone = True),default=datetime.utcnow,server_default = func.now())

