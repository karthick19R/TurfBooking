from fastapi import Depends
from turfbooking.database import session
def get_db():
    db =session()
    try:
        yield db
    finally:
        db.close()
