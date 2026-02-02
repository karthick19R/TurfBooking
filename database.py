from sqlalchemy.orm import sessionmaker,declarative_base
from turfbooking.config import DATABASE_URL
from sqlalchemy import create_engine

print(DATABASE_URL)
engine = create_engine(DATABASE_URL,echo=True)

session = sessionmaker(bind = engine,autoflush = False)
Base = declarative_base()

import turfbooking.models
