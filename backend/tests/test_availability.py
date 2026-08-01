"""Availability + slot computation tests. Owner: backend."""
import pytest


@pytest.mark.skip(reason="TODO: implement once POST /tutors/me/availability is implemented")
async def test_availability_rejects_end_time_before_start_time(client):
    """Creating an availability block where end_time <= start_time should
    be rejected with a 422 from the AvailabilityCreate validator, and
    separately should be unrepresentable at the DB layer thanks to
    ck_availability_end_after_start."""


@pytest.mark.skip(
    reason="TODO: implement once services.availability_service.compute_available_slots exists"
)
async def test_slot_computation_subtracts_existing_booking(client):
    """Given a tutor with one weekly availability block and one existing
    PENDING or CONFIRMED booking inside it, compute_available_slots should
    return the block with the booked interval removed — not the whole
    block, and not an empty result."""
