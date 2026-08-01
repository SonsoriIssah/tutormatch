"""Booking schemas. Owner: backend."""
import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.models.booking import BookingStatus


class BookingCreate(BaseModel):
    tutor_profile_id: uuid.UUID
    subject_id: int
    starts_at: datetime
    ends_at: datetime
    note: str | None = Field(default=None, max_length=2000)

    @model_validator(mode="after")
    def check_end_after_start(self) -> "BookingCreate":
        if self.ends_at <= self.starts_at:
            raise ValueError("ends_at must be after starts_at")
        return self


class BookingRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    tutor_profile_id: uuid.UUID
    student_profile_id: uuid.UUID
    subject_id: int
    starts_at: datetime
    ends_at: datetime
    status: BookingStatus
    note: str | None
    created_at: datetime
