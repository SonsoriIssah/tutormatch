"""Tutor profile schemas, including search list/detail views. Owner: backend."""
import uuid
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.subject import SubjectRead
from app.schemas.user import UserRead


class TutorSortOption(str, Enum):
    RATE_ASC = "rate_asc"
    RATE_DESC = "rate_desc"
    EXPERIENCE_DESC = "experience_desc"
    NEWEST = "newest"


class TutorProfileUpdate(BaseModel):
    bio: str | None = None
    hourly_rate: Decimal = Field(max_digits=10, decimal_places=2, gt=0)
    currency: str = Field(min_length=3, max_length=3, default="GHS")
    years_experience: int = Field(ge=0, default=0)
    education: str | None = None
    levels_taught: list[str] = Field(default_factory=list)


class TutorSubjectsUpdate(BaseModel):
    subject_ids: list[int] = Field(min_length=1)


class TutorProfileRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    bio: str | None
    hourly_rate: Decimal
    currency: str
    years_experience: int
    education: str | None
    levels_taught: list[str]
    is_verified: bool
    subjects: list[SubjectRead] = Field(default_factory=list)


class TutorListItem(BaseModel):
    """Row shape returned by GET /tutors search results."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    full_name: str
    hourly_rate: Decimal
    currency: str
    years_experience: int
    is_verified: bool
    subjects: list[SubjectRead] = Field(default_factory=list)


class TutorListResponse(BaseModel):
    items: list[TutorListItem]
    total: int
    page: int
    page_size: int


class TutorDetail(TutorProfileRead):
    """GET /tutors/{id} — profile plus the owning user's public info."""

    user: UserRead
