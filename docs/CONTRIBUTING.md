# Contributing

Three of us, working in parallel on backend / frontend / database. These
rules exist to keep that from turning into merge conflicts and stepped-on
work.

## Branches

Name branches `feat/<area>-<description>`, e.g. `feat/backend-booking-service`,
`feat/frontend-tutor-search-page`, `feat/database-availability-indexes`. Use
`fix/`, `refactor/`, `docs/`, `test/` in place of `feat/` where appropriate.

**Branches live a maximum of two days.** If a branch is still open after two
days, either merge what's done and open a follow-up branch for the rest, or
flag it to the other two so we can help unblock it. Long-lived branches are
exactly what causes migration conflicts and merge pain on a 3-person team.

## Reviews

- **One approval required** before merging.
- **Nobody merges their own PR** — even with an approval, someone else clicks
  merge. This is a second pair of eyes at the point where it actually
  matters.

## Commits

Prefix every commit:

- `feat:` — new functionality
- `fix:` — bug fix
- `refactor:` — no behavior change
- `docs:` — documentation only
- `test:` — tests only

## Alembic migrations — read this before running `alembic revision`

**Only one person generates a migration at a time.** Alembic migrations form
a linear chain (`down_revision` points at the previous one). If two people
each branch off the same `head` and generate migrations independently, you
get **multiple heads** — Alembic won't know which one is current, and
`alembic upgrade head` will fail.

Before running `alembic revision --autogenerate`, pull `main` and confirm
nobody else has an open PR that touches `backend/alembic/versions/`. If
you're about to touch `app/models/`, say so first.

**If you end up with multiple heads anyway:**

```bash
alembic heads              # confirm there's more than one
alembic merge -m "merge heads" <head1> <head2>
alembic upgrade head
```

Commit the generated merge migration like any other.

## Out of scope for v1

See [BACKLOG.md](BACKLOG.md) before adding anything that isn't strictly
needed for the core booking flow — it's easy for scope to creep back in
mid-review.
