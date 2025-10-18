from modules.items.dto import ItemResponse
from modules.items.models import ItemRecord


def build_item_kwargs(payload: dict) -> dict:
    """Prepare ORM keyword arguments from a GitHub payload."""
    return {
        "external_id": payload.get("id"),
        "login": payload.get("login"),
        "avatar_url": payload.get("avatar_url"),
        "html_url": payload.get("html_url"),
        "payload": payload,
    }


def to_item_response(record: ItemRecord) -> ItemResponse:
    """Convert an `ItemRecord` model into `ItemResponse`."""
    return ItemResponse(
        id=record.id,
        external_id=record.external_id,
        login=record.login,
        avatar_url=record.avatar_url,
        html_url=record.html_url,
        recorded_at=record.recorded_at,
    )
