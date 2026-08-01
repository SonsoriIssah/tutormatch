"""Tutor search/profile/availability endpoints. Owner: backend."""
import uuid
from datetime import date
from decimal import Decimal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import require_tutor
from app.database import get_db
from app.models.user import User
from app.schemas.availability import AvailabilityCreate, AvailabilityRead, SlotRead
from app.schemas.tutor import (
    TutorDetail,
    TutorListResponse,
    TutorProfileRead,
    TutorProfileUpdate,
    TutorSortOption,
    TutorSubjectsUpdate,
)

router = APIRouter()


@router.get("", response_model=TutorListResponse)
async def search_tutors(
    subject_id: int | None = Query(default=None),
    min_rate: Decimal | None = Query(default=None, ge=0),
    max_rate: Decimal | None = Query(default=None, ge=0),
    level: str | None = Query(default=None),
    day_of_week: int | None = Query(default=None, ge=0, le=6),
    q: str | None = Query(default=None, description="Free-text search over name/bio"),
    sort: TutorSortOption = Query(default=TutorSortOption.NEWEST),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
) -> TutorListResponse:
    # TODO: delegate to services.search_service.search_tutors with these
    # filters, paginate, return TutorListResponse. See that module's
    # docstring for the filtering/sorting contract.
    raise NotImplementedError


@router.get("/{tutor_id}", response_model=TutorDetail)
async def get_tutor(tutor_id: uuid.UUID, db: AsyncSession = Depends(get_db)) -> TutorDetail:
    # TODO: load TutorProfile by id with user + subjects eagerly loaded.
    # Raise NotFoundError if missing.
    raise NotImplementedError


@router.put("/me", response_model=TutorProfileRead)
async def update_my_profile(
    payload: TutorProfileUpdate,
    current_user: User = Depends(require_tutor),
    db: AsyncSession = Depends(get_db),
) -> TutorProfileRead:
    # TODO: update the caller's TutorProfile fields from payload, commit,
    # return it.
    raise NotImplementedError


@router.put("/me/subjects", response_model=TutorProfileRead)
async def update_my_subjects(
    payload: TutorSubjectsUpdate,
    current_user: User = Depends(require_tutor),
    db: AsyncSession = Depends(get_db),
) -> TutorProfileRead:
    # TODO: replace the caller's tutor_subjects rows with payload.subject_ids.
    # Validate every id exists; raise ValidationAppError otherwise.
    raise NotImplementedError


@router.get("/me/availability", response_model=list[AvailabilityRead])
async def list_my_availability(
    current_user: User = Depends(require_tutor),
    db: AsyncSession = Depends(get_db),
) -> list[AvailabilityRead]:
    # TODO: return all Availability rows for the caller's tutor profile.
    raise NotImplementedError


@router.post(
    "/me/availability", response_model=AvailabilityRead, status_code=status.HTTP_201_CREATED
)
async def create_my_availability(
    payload: AvailabilityCreate,
    current_user: User = Depends(require_tutor),
    db: AsyncSession = Depends(get_db),
) -> AvailabilityRead:
    # TODO: create an Availability row for the caller's tutor profile.
    # Consider rejecting/warning on overlapping blocks for the same day.
    raise NotImplementedError


@router.delete("/me/availability/{availability_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_my_availability(
    availability_id: uuid.UUID,
    current_user: User = Depends(require_tutor),
    db: AsyncSession = Depends(get_db),
) -> None:
    # TODO: delete the Availability row if it belongs to the caller's tutor
    # profile. Raise NotFoundError otherwise (don't leak other tutors' ids).
    raise NotImplementedError


@router.get("/{tutor_id}/slots", response_model=list[SlotRead])
async def get_tutor_slots(
    tutor_id: uuid.UUID,
    date_from: date = Query(...),
    date_to: date = Query(...),
    db: AsyncSession = Depends(get_db),
) -> list[SlotRead]:
    # TODO: delegate to services.availability_service to expand the tutor's
    # recurring availability into concrete bookable slots over
    # [date_from, date_to], with existing bookings subtracted out.
    raise NotImplementedError
