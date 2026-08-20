"""
Database operations for creating shortened URLs.
"""

import secrets
import string

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import URL


def generate_short_code(length: int = 6) -> str:
    """Generate a random alphanumeric short code."""

    characters = string.ascii_letters + string.digits

    return "".join(
        secrets.choice(characters)
        for _ in range(length)
    )


def create_url(db: Session, original_url: str) -> URL:
    """
    Create and persist a shortened URL.

    Generates a unique short code, stores the URL mapping
    in PostgreSQL, and returns the created database record.
    """

    while True:
        short_code = generate_short_code()

        existing_url = db.scalar(
            select(URL).where(URL.short_code == short_code)
        )

        if existing_url is not None:
            continue

        new_url = URL(
            original_url=original_url,
            short_code=short_code,
        )

        db.add(new_url)

        try:
            db.commit()
            db.refresh(new_url)
            return new_url

        except IntegrityError:
            # Retry if another request created the same code concurrently.
            db.rollback()