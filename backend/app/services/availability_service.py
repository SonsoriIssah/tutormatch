"""Expands recurring weekly availability into concrete bookable slots. Owner: backend."""
import uuid
from datetime import date

from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.availability import SlotRead


async def compute_available_slots(
    db: AsyncSession,
    tutor_profile_id: uuid.UUID,
    date_from: date,
    date_to: date,
    slot_duration_minutes: int = 60,
) -> list[SlotRead]:
    """Expand a tutor's recurring weekly Availability blocks into concrete,
    bookable datetime slots over [date_from, date_to], with existing
    bookings subtracted out.

    Algorithm outline:
      1. Load all Availability rows for tutor_profile_id.
      2. For each calendar date in [date_from, date_to], find the block(s)
         matching that date's day_of_week and materialize them into a
         concrete [start_dt, end_dt) interval in UTC.
      3. Load all Booking rows for this tutor with status in
         (PENDING, CONFIRMED) whose [starts_at, ends_at) overlaps the date
         range.
      4. Subtract each booking interval from the materialized availability
         intervals (interval difference, not simple filtering — a booking
         can remove part of a block, not just all of it).
      5. Split whatever intervals remain into slot_duration_minutes chunks.
      6. Drop any chunk whose start is in the past (relative to now).
      7. Return the remaining chunks as SlotRead(starts_at, ends_at).

    Edge cases to handle:
      - A booking exactly touching a block's edge (booking.starts_at ==
        block start or booking.ends_at == block end) must not leave a
        zero-length remainder.
      - A booking strictly inside a block splits it into two separate
        available intervals (before and after the booking).
      - A block that spans midnight (end_time < start_time is rejected at
        the model/schema level, so this cannot happen for a single row —
        but a tutor may have adjacent blocks like Mon 22:00-23:59 and
        Tue 00:00-02:00 that should NOT be merged across the day boundary
        since they come from distinct day_of_week rows).
      - A tutor with no availability rows at all returns an empty list, not
        an error.
      - date_from == date_to (single day) and date_from > date_to (invalid
        range) should both be handled explicitly by the caller/router.

    TODO: implement per the algorithm above.
    """
    raise NotImplementedError
