# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

All commands use UV and must be run from the project root.

**Run the dev server:**
```
uv run uvicorn app.main:app --reload
```

**Run all tests:**
```
uv run pytest -v
```

**Run a single test:**
```
uv run pytest tests/test_users.py::test_get_all_users_returns_200 -v
```

**Add a dependency:**
```
uv add <package>
uv add --dev <package>   # dev/test dependency
```

## Architecture

The app is a FastAPI project managed by UV. The entry point is `app/main.py`, which creates the `FastAPI` instance and registers routers via `include_router`.

**Request flow:** `app/main.py` → `app/routers/<entity>.py` → `app/models.py`

- `app/models.py` — Pydantic models (data shapes and validation). All entities live here.
- `app/routers/` — One file per resource (e.g. `users.py`). Each file owns its `APIRouter`, its in-memory store (`_<entity>s` module-level list), and a `get_<entity>_store()` accessor function used by tests to reach the store without going through HTTP.
- `tests/` — Uses FastAPI's `TestClient` (backed by `httpx`). Import `app` from `app.main` and create one shared `client = TestClient(app)` at module level.

**In-memory store pattern:** The store is a module-level list in each router file. The `get_<entity>_store()` function is the single point of access — route handlers call it, and tests can call it directly or monkey-patch it when state isolation is needed.

When adding a new resource, follow this pattern: add a Pydantic model to `app/models.py`, create `app/routers/<resource>.py` with its store and router, then register the router in `app/main.py`.
