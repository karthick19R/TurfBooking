from faker import Faker
from sqlalchemy.exc import IntegrityError
from passlib.context import CryptContext
# import sys
# sys.path.append('../turfbooking')
from turfbooking import database
from turfbooking.models.user import User

fake = Faker()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_users(count: int = 10):
    db = database.session()
    try:
        for _ in range(count):
            user = User(
                name=fake.name(),
                phone_number=fake.unique.msisdn()[:20],
                email=fake.unique.email(),
                password=pwd_context.hash("password123")
            )
            db.add(user)

        db.commit()
        print(f"{count} users seeded")

    except Exception as e:
        db.rollback()
        print("Error in seeding:", e)

    finally:
        db.close()

if __name__ == "__main__":
    seed_users(10)
