"""
FastAPI application for the URL Shortener API.

Provides endpoints for creating shortened URLs and redirecting
short codes to their original URLs.
"""

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app import crud
from app.database import Base, engine, get_db
from app.models import URL
from app.schemas import URLCreate, URLResponse


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="URL Shortener API",
    description="A simple URL shortener built with FastAPI and PostgreSQL.",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    """Check whether the API can successfully connect to PostgreSQL."""
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }

    except Exception:
        return {
            "status": "unhealthy",
            "database": "disconnected",
        }


@app.post("/shorten", response_model=URLResponse)
def shorten_url(
    url_data: URLCreate,
    request: Request,
    db: Session = Depends(get_db),
):
    """Create a shortened URL and store its mapping in PostgreSQL."""

    new_url = crud.create_url(
        db=db,
        original_url=str(url_data.url),
    )

    short_url = str(request.base_url) + new_url.short_code

    return {
        "short_url": short_url,
    }


@app.get("/{short_code}")
def redirect_to_original(
    short_code: str,
    db: Session = Depends(get_db),
):
    """Redirect a valid short code to its original URL."""

    url = db.scalar(
        select(URL).where(URL.short_code == short_code)
    )

    if url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found",
        )

    return RedirectResponse(
        url=url.original_url,
        status_code=307,
    )