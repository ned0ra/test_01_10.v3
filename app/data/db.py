from asyncio import current_task
from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker, async_scoped_session
from app.config import get_settings
from typing import AsyncGenerator


DEFAULT_COLLATION = 'utf8mb4_bin'


settings = get_settings()
engine = create_async_engine(
    settings.db_url,
    pool_size=250,
    pool_recycle=3600,
    max_overflow=-1
)
smkr = async_sessionmaker(
    engine, class_=AsyncSession,
    expire_on_commit=False, autoflush=False
)

async_session = async_scoped_session(smkr, scopefunc=current_task)

Base = declarative_base()


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Берём из пула соединение к базе данных
    :return:
    """
    async with async_session() as session:
        yield session
