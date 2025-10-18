import httpx
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from modules.items.dto import FetchRequest
from modules.items.helpers import build_item_kwargs
from modules.items.models import ItemRecord
from vendors.github.client import github_client


class ExternalAPIError(Exception):
    """Raised when fetching data from the external API fails."""


async def fetch_and_store_items(
    request: FetchRequest,
    session: AsyncSession,
) -> list[ItemRecord]:
    """Fetch items from GitHub and persist the new ones."""
    try:
        payloads = await github_client.fetch_users(
            since=request.since,
            per_page=request.per_page,
        )
    except httpx.TimeoutException as exc:
        raise ExternalAPIError("External API request timed out") from exc
    except httpx.HTTPError as exc:
        raise ExternalAPIError("External API request failed") from exc

    external_ids = [payload.get("id") for payload in payloads if payload.get("id") is not None]
    new_records: list[ItemRecord] = []

    if external_ids:
        existing_stmt = select(ItemRecord.external_id).where(ItemRecord.external_id.in_(external_ids))
        existing_result = await session.execute(existing_stmt)
        existing_ids = set(existing_result.scalars().all())
    else:
        existing_ids = set()

    for payload in payloads:
        external_id = payload.get("id")
        if external_id is None or external_id in existing_ids:
            continue
        record = ItemRecord(**build_item_kwargs(payload))
        session.add(record)
        new_records.append(record)

    if new_records:
        await session.flush()

    return new_records


async def fetch_items(
    session: AsyncSession,
    limit: int,
    offset: int,
) -> tuple[list[ItemRecord], int]:
    """Fetch stored items with pagination."""
    items_stmt = (
        select(ItemRecord)
        .order_by(ItemRecord.recorded_at.desc(), ItemRecord.id.desc())
        .limit(limit)
        .offset(offset)
    )
    records_result = await session.execute(items_stmt)
    records = list(records_result.scalars().all())

    count_stmt = select(func.count()).select_from(ItemRecord)
    total = (await session.execute(count_stmt)).scalar_one()

    return records, total
