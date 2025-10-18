from datetime import datetime

from pydantic import BaseModel, Field


class FetchRequest(BaseModel):
    """Request payload for fetching GitHub users."""

    since: int | None = Field(default=None, ge=0)
    per_page: int = Field(default=5, ge=1, le=100)


class ItemResponse(BaseModel):
    """Serialized representation of a stored item."""

    id: int
    external_id: int
    login: str
    avatar_url: str | None
    html_url: str | None
    recorded_at: datetime


class PaginatedItemsResponse(BaseModel):
    """Paginated payload of stored items."""

    items: list[ItemResponse]
    total: int
    limit: int
    offset: int
