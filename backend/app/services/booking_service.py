"""Booking creation and state-machine transitions. Owner: backend."""
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.booking import Booking, BookingStatus
from app.models.user import User
from app.schemas.booking import BookingCreate

# Valid transitions. Any (from, to) pair not listed here must be rejected.
ALLOWED_TRANSITIONS: dict[BookingStatus, set[BookingStatus]] = {
    BookingStatus.PENDING: {BookingStatus.CONFIRMED, BookingStatus.DECLINED, BookingStatus.CANCELLED},
    BookingStatus.CONFIRMED: {BookingStatus.CANCELLED, BookingStatus.COMPLETED},
    BookingStatus.DECLINED: set(),
    BookingStatus.CANCELLED: set(),
    BookingStatus.COMPLETED: set(),
}


async def create_booking(db: AsyncSession, student_user: User, payload: BookingCreate) -> Booking:
    """Create a booking after running the full validation chain, in order:

      1. Slot is in the future (payload.starts_at > now).
      2. Slot falls within the tutor's recurring availability for that day
         of week (see availability_service — reuse its interval logic
         rather than re-deriving it here).
      3. Slot duration is within acceptable bounds (e.g. a configured
         min/max session length — not yet finalized, see docs/BACKLOG.md
         if this needs product input).
      4. The tutor actually teaches payload.subject_id (check
         tutor_subjects).
      5. Insert the row. The DB-level exclusion constraint
         (no_overlapping_active_bookings, see docs/DATABASE.md) is the
         final race-safe guard against double-booking two concurrent
         requests for the same slot — catch the resulting IntegrityError
         and translate it to ConflictError (409), don't try to pre-check
         for overlaps in Python and treat that as sufficient.

    Raises (via app.core.exceptions): ValidationAppError for 1-4,
    ConflictError for 5.

    TODO: implement per the chain above.
    """
    raise NotImplementedError


async def transition_booking(
    db: AsyncSession, booking: Booking, new_status: BookingStatus, actor: User
) -> Booking:
    """Move `booking` to `new_status`, enforcing:

      - The transition is allowed per ALLOWED_TRANSITIONS.
      - `actor` is a participant on the booking (tutor or student side,
         depending on the transition — see the TODOs on each caller in
         api/v1/bookings.py for which role may perform which transition).
      - Status-specific side constraints, e.g. COMPLETE is only valid once
        booking.ends_at is in the past.

    Raises ValidationAppError for an illegal transition, ForbiddenError if
    the actor isn't allowed to perform it.

    TODO: implement per the rules above.
    """
    raise NotImplementedError
