from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from .settings import DATABASE_URL
engine = create_async_engine(DATABASE_URL)

async def get_session():
    async with AsyncSession(engine) as session:
        yield session