# API Contract

Base URL: `/api/v1`. This is the contract the frontend builds against — every
request/response shape below is a Pydantic schema in `backend/app/schemas/`,
even though the endpoint logic behind them is currently stubbed
(`raise NotImplementedError`).

Auth column: **none** (public), **bearer** (any authenticated user), **tutor**
(authenticated + `role == tutor`), **student** (authenticated + `role ==
student`), **participant** (authenticated + must be the tutor or student on
the resource — enforced in the handler, not by a role dependency).

## Auth

| Method | Path | Auth | Request | Response | Status |
|---|---|---|---|---|---|
| POST | `/auth/register` | none | `RegisterRequest` | `UserRead` | 201, 409 (duplicate email), 422 |
| POST | `/auth/login` | none | `LoginRequest` | `TokenResponse` | 200, 401 (bad credentials), 422 |
| POST | `/auth/refresh` | none | `RefreshRequest` | `TokenResponse` | 200, 401 (invalid/expired refresh token) |
| GET | `/auth/me` | bearer | — | `UserRead` | 200, 401 |

## Subjects

| Method | Path | Auth | Request | Response | Status |
|---|---|---|---|---|---|
| GET | `/subjects` | none | — | `list[SubjectRead]` | 200 |

## Tutors

| Method | Path | Auth | Request | Response | Status |
|---|---|---|---|---|---|
| GET | `/tutors` | none | query: `subject_id, min_rate, max_rate, level, day_of_week, q, sort, page, page_size` | `TutorListResponse` | 200, 422 (bad query params) |
| GET | `/tutors/{id}` | none | — | `TutorDetail` | 200, 404 |
| PUT | `/tutors/me` | tutor | `TutorProfileUpdate` | `TutorProfileRead` | 200, 401, 403, 422 |
| PUT | `/tutors/me/subjects` | tutor | `TutorSubjectsUpdate` | `TutorProfileRead` | 200, 401, 403, 422 |
| GET | `/tutors/me/availability` | tutor | — | `list[AvailabilityRead]` | 200, 401, 403 |
| POST | `/tutors/me/availability` | tutor | `AvailabilityCreate` | `AvailabilityRead` | 201, 401, 403, 422 |
| DELETE | `/tutors/me/availability/{id}` | tutor | — | — | 204, 401, 403, 404 |
| GET | `/tutors/{id}/slots` | none | query: `date_from, date_to` | `list[SlotRead]` | 200, 404, 422 |

`sort` is one of: `rate_asc`, `rate_desc`, `experience_desc`, `newest`.

## Students

| Method | Path | Auth | Request | Response | Status |
|---|---|---|---|---|---|
| PUT | `/students/me` | student | `StudentProfileUpdate` | `StudentProfileRead` | 200, 401, 403, 422 |
| PUT | `/students/me/subjects` | student | `StudentSubjectsUpdate` | `StudentProfileRead` | 200, 401, 403, 422 |

## Bookings

| Method | Path | Auth | Request | Response | Status |
|---|---|---|---|---|---|
| POST | `/bookings` | student | `BookingCreate` | `BookingRead` | 201, 401, 403, 409 (slot taken), 422 |
| GET | `/bookings` | bearer | query: `status, when` (`when` is `upcoming` \| `past`) | `list[BookingRead]` | 200, 401 |
| GET | `/bookings/{id}` | participant | — | `BookingRead` | 200, 401, 403, 404 |
| PATCH | `/bookings/{id}/confirm` | tutor (participant) | — | `BookingRead` | 200, 401, 403, 404, 422 (illegal transition) |
| PATCH | `/bookings/{id}/decline` | tutor (participant) | — | `BookingRead` | 200, 401, 403, 404, 422 |
| PATCH | `/bookings/{id}/cancel` | participant | — | `BookingRead` | 200, 401, 403, 404, 422 |
| PATCH | `/bookings/{id}/complete` | tutor (participant) | — | `BookingRead` | 200, 401, 403, 404, 422 |

`status` is one of: `pending`, `confirmed`, `declined`, `cancelled`,
`completed`. Valid transitions are enforced by
`app/services/booking_service.ALLOWED_TRANSITIONS`.

## Error shape

Every error response (raised via an `AppError` subclass in
`core/exceptions.py`) has the same shape:

```json
{ "detail": "human-readable message", "code": "machine_readable_code" }
```
