# from typing import AsyncGenerator

# from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
# from sqlalchemy.orm import declarative_base, sessionmaker
# from settings import POSTGRES_PASSWORD, POSTGRES_USER, POSTGRES_DB

# Base = declarative_base()


# def get_database_url() -> str:
#     """
#     Construct the database URL for SQLAlchemy.
#     """
#     return f"postgresql+psycopg://{POSTGRES_USER}:{POSTGRES_PASSWORD}@localhost:5432/{POSTGRES_DB}"


# engine = create_async_engine(get_database_url())
# session_factory = async_sessionmaker(bind=engine, expire_on_commit=False)


# async def create_database_session() -> AsyncGenerator[AsyncSession, None]:
#     """
#     Create a new database session.
#     """
#     async with session_factory() as session:
#         yield session

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session

Base = declarative_base()

def get_database_url() -> str:
    return os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://todo:secret@localhost:5432/todos",
    )

engine = create_engine(get_database_url(), pool_pre_ping=True, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()