import httpx

from configs import get_settings


class GitHubClient:
    """HTTP client for interacting with the GitHub REST API."""

    def __init__(self) -> None:
        settings = get_settings()
        timeout = httpx.Timeout(settings.github_timeout_seconds)
        self._client = httpx.AsyncClient(
            base_url=settings.github_api_base_url,
            timeout=timeout,
            headers={"Accept": "application/vnd.github+json"},
        )

    async def fetch_users(self, since: int | None, per_page: int) -> list[dict]:
        """Fetch public GitHub users."""
        params = {"per_page": per_page}
        if since is not None:
            params["since"] = since
        response = await self._client.get("/users", params=params)
        response.raise_for_status()
        return response.json()

    async def aclose(self) -> None:
        """Close the underlying HTTP client."""
        await self._client.aclose()


github_client = GitHubClient()
