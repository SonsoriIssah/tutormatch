# TutorMatch

A web platform where students find tutors by subject, price, and availability,
then book sessions.

## Stack

| Layer | Tech |
|---|---|
| Backend | Python 3.11+, FastAPI, SQLAlchemy 2.x (async, typed), Alembic, Pydantic v2 |
| Database | PostgreSQL 15 |
| Auth | JWT access + refresh tokens (`python-jose`), `passlib[bcrypt]` |
| Frontend | React + Vite + TailwindCSS |
| Local dev | Docker Compose (Postgres) |
| Tests | pytest + httpx.AsyncClient |

## Prerequisites

- Python 3.11+
- Node.js 20+
- Docker + Docker Compose

## Local setup — backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # fill in real values, especially JWT_SECRET_KEY
```

Start Postgres (from the repo root):

```bash
docker compose up -d
```

Run migrations:

```bash
cd backend
alembic upgrade head
```

Seed dev data (optional):

```bash
python -m app.seed
```

Run the API:

```bash
uvicorn app.main:app --reload
```

The API is now at `http://localhost:8000`, docs at `http://localhost:8000/docs`,
health check at `http://localhost:8000/health`.

## Local setup — frontend

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

The app is now at `http://localhost:5173`.

## Running tests

Backend tests need a Postgres reachable at `TEST_DATABASE_URL` (see
`backend/tests/conftest.py`; defaults to a `tutormatch_test` database on the
same local Postgres instance). Create it once:

```bash
docker exec -it tutormatch-db psql -U tutormatch -c "CREATE DATABASE tutormatch_test;"
docker exec -it tutormatch-db psql -U tutormatch -d tutormatch_test -c "CREATE EXTENSION IF NOT EXISTS btree_gist;"
```

Then:

```bash
cd backend
pytest
```

## Who owns what

| Role | Owns |
|---|---|
| Backend | `backend/app/` (API, schemas, services, core), auth, business logic, tests |
| Frontend | `frontend/` — all React code, UI/UX, client-side state |
| Database | `backend/app/models/`, `backend/alembic/`, `docker-compose.yml`, schema design and migrations |

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) for branching and PR rules,
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the system overview, and
[docs/API.md](docs/API.md) for the full endpoint contract.
