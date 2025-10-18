from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from configs import get_settings
from database import init_db
from modules.items.route import router as items_router
from vendors.github.client import github_client


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Manage startup and shutdown tasks for the FastAPI application."""
    await init_db()
    try:
        yield
    finally:
        await github_client.aclose()


settings = get_settings()
app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.include_router(items_router)
