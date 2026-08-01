"""Availability schemas: recurring weekly blocks and computed bookable slots. Owner: backend."""
import uuid
from datetime import datetime, time

from pydantic import BaseModel, ConfigDict, Field, model_validator


class AvailabilityCreate(BaseModel):
    day_of_week: int = Field(ge=0, le=6, description="0 = Monday ... 6 = Sunday")
    start_time: time
    end_time: time

    @model_validator(mode="after")
    def check_end_after_start(self) -> "AvailabilityCreate":
        if self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time")
        return self


class AvailabilityRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    tutor_profile_id: uuid.UUID
    day_of_week: int
    start_time: time
    end_time: time


class SlotRead(BaseModel):
    """A concrete, bookable time interval computed from a tutor's recurring
    availability minus existing bookings. Not a DB row — produced by
    app/services/availability_service.py."""

    starts_at: datetime
    ends_at: datetime
