"""
Database configuration and SQLAlchemy session management.

Connects the FastAPI application to PostgreSQL and provides
database sessions for API requests.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


settings = Settings()

engine = create_engine(settings.database_url)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """Base class for SQLAlchemy database models."""

    pass


def get_db():
    """Provide a database session and close it after the request."""

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()