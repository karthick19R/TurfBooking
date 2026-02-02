from turfbooking.database import Base,engine
from turfbooking.models.turf import Turf
from turfbooking.models.turfslots import TurfSlots
from turfbooking.models.user import User
Base.metadata.create_all(bind=engine)
print("Tables created successfully")