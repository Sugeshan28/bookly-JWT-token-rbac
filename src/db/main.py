from sqlmodel import create_engine,text,SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine
from src.config import config
from sqlalchemy.orm import sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession

async_engine = AsyncEngine(
    create_engine(
    url=config.DATABASE_URL,
    echo=True
))

async def init_db()->None:
    async with async_engine.begin() as conn:
        from src.books.model import Book
        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session()->AsyncSession:
    Session = sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=False  
    )

    async with Session() as session:
        yield session
