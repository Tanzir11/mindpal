from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_session
from modules.items.dto import FetchRequest, ItemResponse, PaginatedItemsResponse
from modules.items.helpers import to_item_response
from modules.items.service import ExternalAPIError, fetch_and_store_items, fetch_items

router = APIRouter(tags=["items"])


@router.post(
    "/fetch",
    response_model=list[ItemResponse],
    status_code=status.HTTP_201_CREATED,
)
async def fetch_items_endpoint(
    request: FetchRequest,
    session: AsyncSession = Depends(get_session),
) -> list[ItemResponse]:
    """Fetch GitHub users, persist them, and return the newly stored records."""
    try:
        records = await fetch_and_store_items(request=request, session=session)
    except ExternalAPIError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from exc
    return [to_item_response(record) for record in records]


@router.get(
    "/items",
    response_model=PaginatedItemsResponse,
)
async def list_items_endpoint(
    limit: int = Query(default=5, ge=1, le=50),
    offset: int = Query(default=0, ge=0),
    session: AsyncSession = Depends(get_session),
) -> PaginatedItemsResponse:
    """Return stored items ordered by recency; defaults to the last five and supports pagination."""
    records, total = await fetch_items(session=session, limit=limit, offset=offset)
    return PaginatedItemsResponse(
        items=[to_item_response(record) for record in records],
        total=total,
        limit=limit,
        offset=offset,
    )
