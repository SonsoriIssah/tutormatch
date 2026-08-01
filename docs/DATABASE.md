# Database

PostgreSQL 15. Schema source of truth is `backend/app/models/`; migrations
are hand/auto-generated into `backend/alembic/versions/`.

## Entity relationship diagram

```
┌─────────────┐        ┌──────────────────┐        ┌─────────────────┐
│   users      │1      1│  tutor_profiles   │1      *│  availability    │
│─────────────│◄───────│──────────────────│◄───────│─────────────────│
│ id (PK)      │        │ id (PK)           │        │ id (PK)          │
│ email        │        │ user_id (FK,uniq) │        │ tutor_profile_id │
│ password_hash│        │ bio               │        │ day_of_week      │
│ full_name    │        │ hourly_rate       │        │ start_time       │
│ role         │        │ currency          │        │ end_time         │
│ phone        │        │ years_experience  │        └─────────────────┘
│ is_active    │        │ education         │
│ created_at   │        │ levels_taught[]   │        ┌─────────────────┐
└─────────────┘        │ is_verified       │       *│  tutor_subjects  │
       │1               └──────────────────┘◄───────│─────────────────│
       │                        │1                   │ tutor_profile_id │
       │1                       │*                    │ subject_id       │
       ▼                        ▼                     └────────┬────────┘
┌─────────────────┐    ┌──────────────────┐                    │*
│ student_profiles │    │    bookings       │                    ▼
│─────────────────│1  *│──────────────────│           ┌─────────────────┐
│ id (PK)          │◄───│ id (PK)           │          │    subjects      │
│ user_id (FK,uniq)│    │ tutor_profile_id  │──────────│─────────────────│
│ level            │    │ student_profile_id│    *  1  │ id (PK)          │
│ bio              │    │ subject_id (FK)   │─────────►│ name             │
└─────────────────┘    │ starts_at         │           │ slug             │
       │1                │ ends_at           │           └─────────────────┘
       │*                │ status            │                    ▲
       ▼                 │ note              │                    │*
┌──────────────────┐     │ created_at        │           ┌────────┴────────┐
│ student_subjects  │     └──────────────────┘           │ student_subjects │
│──────────────────│                                     │─────────────────│
│ student_profile_id│                                     │ student_profile_id
│ subject_id         │                                     │ subject_id       │
└──────────────────┘                                     └─────────────────┘
```

## Tables

### users
| Column | Type | Notes |
|---|---|---|
| id | uuid | PK |
| email | varchar(255) | unique, case-insensitive (see indexes) |
| password_hash | varchar(255) | |
| full_name | varchar(255) | |
| role | enum(`student`, `tutor`) | |
| phone | varchar(32) | nullable |
| is_active | boolean | default true |
| created_at | timestamptz | default now() |

### subjects
| Column | Type | Notes |
|---|---|---|
| id | serial | PK |
| name | varchar(100) | unique |
| slug | varchar(100) | unique |

### tutor_profiles
| Column | Type | Notes |
|---|---|---|
| id | uuid | PK |
| user_id | uuid | FK → users.id, unique |
| bio | text | nullable |
| hourly_rate | numeric(10,2) | |
| currency | char(3) | default `GHS` |
| years_experience | int | default 0 |
| education | text | nullable |
| levels_taught | text[] | |
| is_verified | boolean | default false |

### student_profiles
| Column | Type | Notes |
|---|---|---|
| id | uuid | PK |
| user_id | uuid | FK → users.id, unique |
| level | varchar(100) | nullable |
| bio | text | nullable |

### tutor_subjects (join table)
| Column | Type | Notes |
|---|---|---|
| tutor_profile_id | uuid | FK → tutor_profiles.id, PK (composite) |
| subject_id | int | FK → subjects.id, PK (composite) |

### student_subjects (join table)
| Column | Type | Notes |
|---|---|---|
| student_profile_id | uuid | FK → student_profiles.id, PK (composite) |
| subject_id | int | FK → subjects.id, PK (composite) |

### availability
| Column | Type | Notes |
|---|---|---|
| id | uuid | PK |
| tutor_profile_id | uuid | FK → tutor_profiles.id |
| day_of_week | smallint | 0=Monday ... 6=Sunday |
| start_time | time | |
| end_time | time | CHECK end_time > start_time |

### bookings
| Column | Type | Notes |
|---|---|---|
| id | uuid | PK |
| tutor_profile_id | uuid | FK → tutor_profiles.id |
| student_profile_id | uuid | FK → student_profiles.id |
| subject_id | int | FK → subjects.id |
| starts_at | timestamptz | |
| ends_at | timestamptz | CHECK ends_at > starts_at |
| status | enum(`pending`,`confirmed`,`declined`,`cancelled`,`completed`) | default `pending` |
| note | text | nullable |
| created_at | timestamptz | default now() |

All datetimes use `timestamptz`, even though v1 only targets a single
timezone — see [BACKLOG.md](BACKLOG.md).

## Indexes

| Table | Index | Purpose |
|---|---|---|
| users | unique index on `lower(email)` | case-insensitive uniqueness + fast login lookup |
| tutor_profiles | `hourly_rate` | filter/sort by price in search |
| tutor_subjects | `subject_id` | "which tutors teach X" lookups |
| availability | `(tutor_profile_id, day_of_week)` | slot computation per tutor per day |
| bookings | `(tutor_profile_id, starts_at)` | tutor's schedule / conflict checks |
| bookings | `(student_profile_id, starts_at)` | student's upcoming/past bookings |

## The double-booking problem

Two students could submit booking requests for the same tutor and the same
(or overlapping) time slot within milliseconds of each other. An
application-level check ("is this slot free?" then "create the booking")
has a race window between the check and the insert — under concurrent
requests, both can pass the check before either commits.

The fix is a PostgreSQL **exclusion constraint**, which is enforced
atomically by the database itself, not by application code:

```sql
CREATE EXTENSION IF NOT EXISTS btree_gist;

ALTER TABLE bookings
ADD CONSTRAINT no_overlapping_active_bookings
EXCLUDE USING gist (
    tutor_profile_id WITH =,
    tstzrange(starts_at, ends_at) WITH &&
) WHERE (status IN ('pending', 'confirmed'));
```

This says: no two rows may have the same `tutor_profile_id` AND overlapping
`[starts_at, ends_at)` ranges, as long as both are in an active status. A
`declined`/`cancelled`/`completed` booking no longer counts, so a tutor's
old cancelled slot doesn't block a new booking over the same time.

This constraint is created in the initial Alembic migration
(`backend/alembic/versions/20260801_000001_initial_schema.py`). Application
code in `app/services/booking_service.py` should still validate availability
and reject obviously-invalid requests up front (better UX, a 422 instead of
a raw DB error) — but the exclusion constraint is the actual source of
correctness under concurrency, and a second insert that races past the
application check will fail with a `psycopg`/`asyncpg` `IntegrityError` that
the service layer must catch and translate to a 409.
