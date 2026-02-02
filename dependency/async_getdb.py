from sqlalchemy.ext.asyncio import (
    AsyncSession,
)
from turfbooking.async_database import AsyncSessionLocal
async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session
