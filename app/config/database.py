from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from typing import AsyncGenerator
from sqlalchemy.orm import sessionmaker
from app.config.settings import setting
from sqlalchemy.orm import declarative_base



Base=declarative_base()

async_engine=create_async_engine(
    url=setting.DATABASE_URL,
    echo=False
)

async def init_db():
    async with async_engine.begin() as conn:
        from app.config.models.user_model import User

        await conn.run_sync(User.metadata.create_all)


async def get_session() -> AsyncGenerator[AsyncSession,None]:
    Session=sessionmaker(bind=async_engine,class_=AsyncSession,expire_on_commit=False)

    async with Session() as session:
        yield session