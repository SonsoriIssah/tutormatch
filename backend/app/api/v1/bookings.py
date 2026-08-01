"""Booking lifecycle endpoints. Owner: backend."""
import uuid
from typing import Literal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user, require_student, require_tutor
from app.database import get_db
from app.models.booking import BookingStatus
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingRead

router = APIRouter()


@router.post("", response_model=BookingRead, status_code=status.HTTP_201_CREATED)
async def create_booking(
    payload: BookingCreate,
    current_user: User = Depends(require_student),
    db: AsyncSession = Depends(get_db),
) -> BookingRead:
    # TODO: delegate to services.booking_service.create_booking. See that
    # function's docstring for the full validation chain (slot in future,
    # within tutor availability, duration bounds, tutor teaches subject,
    # DB exclusion constraint catches races -> 409).
    raise NotImplementedError


@router.get("", response_model=list[BookingRead])
async def list_bookings(
    status_filter: BookingStatus | None = Query(default=None, alias="status"),
    when: Literal["upcoming", "past"] | None = Query(default=None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[BookingRead]:
    # TODO: return bookings where the caller is either the tutor or the
    # student, filtered by status_filter and by when (upcoming: starts_at >=
    # now; past: starts_at < now).
    raise NotImplementedError


@router.get("/{booking_id}", response_model=BookingRead)
async def get_booking(
    booking_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> BookingRead:
    # TODO: load the booking. Raise NotFoundError if missing, ForbiddenError
    # if the caller is neither the tutor nor the student on it.
    raise NotImplementedError


@router.patch("/{booking_id}/confirm", response_model=BookingRead)
async def confirm_booking(
    booking_id: uuid.UUID,
    current_user: User = Depends(require_tutor),
    db: AsyncSession = Depends(get_db),
) -> BookingRead:
    # TODO: delegate to services.booking_service.transition_booking(booking,
    # BookingStatus.CONFIRMED, actor=current_user). Only the tutor on the
    # booking may confirm, and only from PENDING.
    raise NotImplementedError


@router.patch("/{booking_id}/decline", response_model=BookingRead)
async def decline_booking(
    booking_id: uuid.UUID,
    current_user: User = Depends(require_tutor),
    db: AsyncSession = Depends(get_db),
) -> BookingRead:
    # TODO: delegate to services.booking_service.transition_booking(booking,
    # BookingStatus.DECLINED, actor=current_user). Only the tutor on the
    # booking may decline, and only from PENDING.
    raise NotImplementedError


@router.patch("/{booking_id}/cancel", response_model=BookingRead)
async def cancel_booking(
    booking_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> BookingRead:
    # TODO: delegate to services.booking_service.transition_booking(booking,
    # BookingStatus.CANCELLED, actor=current_user). Either participant
    # (tutor or student) may cancel, from PENDING or CONFIRMED.
    raise NotImplementedError


@router.patch("/{booking_id}/complete", response_model=BookingRead)
async def complete_booking(
    booking_id: uuid.UUID,
    current_user: User = Depends(require_tutor),
    db: AsyncSession = Depends(get_db),
) -> BookingRead:
    # TODO: delegate to services.booking_service.transition_booking(booking,
    # BookingStatus.COMPLETED, actor=current_user). Only the tutor on the
    # booking may complete, and only from CONFIRMED, and only once
    # ends_at is in the past.
    raise NotImplementedError
