"""
Pydantic schemas used for API request validation and responses.
"""

from pydantic import BaseModel, HttpUrl


class URLCreate(BaseModel):
    """Request schema containing the original URL to shorten."""

    url: HttpUrl


class URLResponse(BaseModel):
    """Response schema containing the generated short URL."""

    short_url: str