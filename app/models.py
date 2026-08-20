"""
SQLAlchemy database models for the URL Shortener API.
"""

from datetime import datetime, timezone

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class URL(Base):
    """Database model representing a shortened URL mapping."""

    __tablename__ = "urls"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    original_url: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    short_code: Mapped[str] = mapped_column(
        String(10),
        unique=True,
        nullable=False,
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )