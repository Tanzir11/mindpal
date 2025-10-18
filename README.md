# FastAPI GitHub Fetcher

This service fetches public GitHub users, stores them in a local SQLite database, and exposes endpoints to trigger new fetches or read the latest records.

## Requirements

- Python 3.9+
- Optional: Docker Desktop

## Setup

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Adjust `.env` if you want to change the database location or GitHub API settings.

## Running Locally

Start the application with Uvicorn:

```bash
uvicorn app:app --reload
```

The service exposes:

- `POST /fetch` – fetches users from GitHub, saves unseen users, and returns the newly stored items.
- `GET /items` – returns stored items ordered by recency. Supports `limit` (default `5`) and `offset` query parameters for pagination.

## Docker

Build and run the container:

```bash
docker build -t test-app .
docker run --env-file .env -p 8000:8000 test-app
```

## Notes

- The database file defaults to `data.db` in the project directory.
- `POST /fetch` uses the GitHub public API and may be rate limited for unauthenticated requests.
