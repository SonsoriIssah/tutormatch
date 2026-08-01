"""Booking creation and lifecycle tests. Owner: backend."""
import pytest


@pytest.mark.skip(reason="TODO: implement once services.booking_service.create_booking exists")
async def test_booking_outside_tutor_availability_is_rejected(client):
    """A booking request for a time range that doesn't fall within any of
    the tutor's recurring availability blocks should be rejected (422),
    even if the tutor has no conflicting bookings."""


@pytest.mark.skip(reason="TODO: implement once services.booking_service.create_booking exists")
async def test_booking_in_the_past_is_rejected(client):
    """A booking request whose starts_at is before the current time should
    be rejected (422), regardless of availability or subject match."""


@pytest.mark.skip(
    reason="TODO: implement once POST /bookings and the exclusion constraint are wired up"
)
async def test_concurrent_bookings_for_same_slot_one_wins(client):
    """Two requests to book the exact same tutor/time slot fired
    concurrently should result in exactly one 201 and one 409 — the DB
    exclusion constraint (no_overlapping_active_bookings) is what
    guarantees this under a race, not an application-level pre-check."""


@pytest.mark.skip(
    reason="TODO: implement once services.booking_service.transition_booking exists"
)
async def test_invalid_state_transition_is_rejected(client):
    """E.g. confirming a booking that is already CANCELLED, or completing
    one that is still PENDING, should be rejected per
    booking_service.ALLOWED_TRANSITIONS rather than silently succeeding."""


@pytest.mark.skip(reason="TODO: implement once GET /bookings/{id} is implemented")
async def test_non_participant_cannot_view_booking(client):
    """An authenticated user who is neither the tutor nor the student on a
    booking should get 403 or 404 from GET /bookings/{id}, not the booking
    data."""
