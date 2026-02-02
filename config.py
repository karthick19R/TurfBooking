print(">>> LOADING turfbooking.config from:", __file__)

import os
from dotenv import load_dotenv
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
print(">>> ENV FILE PATH:", BASE_DIR / ".env")
print(">>> DB_HOST =", os.getenv("DB_HOST"))

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_DATABASE")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

Jwt_secret = os.getenv("Jwt_secretKey")
Jwt_expire =os.getenv("Jwt_expire")
algorithm = os.getenv("algorithm")