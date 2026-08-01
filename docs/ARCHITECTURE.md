# Architecture

## Overview

TutorMatch v1 is a three-tier system: a React SPA, a FastAPI modular
monolith, and PostgreSQL.

```
                         ┌───────────────────────┐
                         │   React SPA (Vite)     │
                         │   frontend/src/         │
                         └───────────┬────────────┘
                                     │ HTTPS / JSON (axios)
                                     ▼
                         ┌───────────────────────┐
                         │   FastAPI backend       │
                         │   backend/app/           │
                         │                         │
                         │  api/v1/  → services/  │
                         │            → models/    │
                         └───────────┬────────────┘
                                     │ asyncpg
                                     ▼
                         ┌───────────────────────┐
                         │   PostgreSQL 15         │
                         │   (Docker Compose)      │
                         └───────────────────────┘
```

## Request lifecycle

1. The SPA calls the API through `frontend/src/api/client.js`, an axios
   instance that attaches the JWT access token and transparently retries
   once through `/auth/refresh` on a 401.
2. FastAPI routes the request through CORS middleware, then to the matching
   router in `app/api/v1/`.
3. Route handlers depend on `core/dependencies.py` (`get_current_user`,
   `require_tutor`, `require_student`) to authenticate/authorize before
   touching any data.
4. Handlers validate input via Pydantic schemas (`app/schemas/`), then
   delegate any non-trivial logic to `app/services/` — routers should stay
   thin.
5. Services operate on SQLAlchemy models (`app/models/`) through an async
   session (`app/database.py`).
6. Responses are serialized back through the same Pydantic schemas, so the
   API's request/response contract is fully described in `app/schemas/`
   and documented in [API.md](API.md).
7. Errors raised as `AppError` subclasses (`core/exceptions.py`) are caught
   by a single exception handler and returned as
   `{"detail": "...", "code": "..."}`.

## Why a modular monolith, not services

Three engineers, one v1 feature set, no operational need yet for independent
scaling or deployment of different parts of the system. A single FastAPI
app with clearly separated layers (`api/` / `services/` / `models/`) gives
each of the three owners a stable boundary to work within — backend logic,
frontend, and schema/migrations — without the coordination and deployment
overhead of separate services. Splitting into services is a decision to
revisit if/when a specific component (e.g. search, notifications) needs to
scale or ship independently — not before.

## Backend folder-by-folder

```
backend/app/
├── main.py           FastAPI app factory: middleware, router registration, /health
├── config.py          Settings loaded from .env via pydantic-settings
├── database.py        Async engine, session factory, get_db dependency
├── models/            SQLAlchemy ORM models — the source of truth for the schema
├── schemas/            Pydantic request/response models — the API contract
├── api/v1/             Route handlers, grouped by resource. Thin: validate → delegate → serialize
├── services/           Business logic: availability expansion, booking state machine, search
├── core/
│   ├── security.py      Password hashing, JWT encode/decode
│   ├── dependencies.py   Auth dependencies (get_current_user, require_tutor, require_student)
│   └── exceptions.py     AppError hierarchy + handler
└── seed.py             Dev-data seed script
```

Migrations live in `backend/alembic/`, generated from `app/models/` and
applied against the Postgres instance defined in `docker-compose.yml`.
