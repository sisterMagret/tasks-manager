from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import QueuePool


DATABASE_URL = "sqlite:///./tasks_manager.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=QueuePool,
)

SessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine
)

Base = declarative_base()


def get_db() -> Generator:
    """Provide a database session for dependency injection.

    Yields:
        Generator: Database session.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
