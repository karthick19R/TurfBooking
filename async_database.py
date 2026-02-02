from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy.orm import declarative_base
from turfbooking.config import DATABASE_URL
import turfbooking.models

ASYNC_DATABASE_URL = DATABASE_URL.replace(
    "postgresql+psycopg2", "postgresql+asyncpg"
)

engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True,
)

AsyncSessionLocal = async_sessionmaker(
    engine, expire_on_commit=False
)

Base = declarative_base()

