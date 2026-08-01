"""Recurring weekly availability blocks for tutors. Owner: database.

Each row is a single weekly recurring block (e.g. "Monday 14:00-16:00").
app/services/availability_service.py expands these into concrete bookable
slots over a date range at request time — no concrete dates are stored here.
"""
import uuid
from datetime import time

from sqlalchemy import CheckConstraint, ForeignKey, Index, SmallInteger, Time
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Availability(Base):
    __tablename__ = "availability"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    tutor_profile_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("tutor_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    # 0 = Monday ... 6 = Sunday, matching datetime.weekday().
    day_of_week: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    start_time: Mapped[time] = mapped_column(Time, nullable=False)
    end_time: Mapped[time] = mapped_column(Time, nullable=False)

    tutor_profile: Mapped["TutorProfile"] = relationship(
        back_populates="availability_blocks"
    )

    __table_args__ = (
        CheckConstraint("end_time > start_time", name="ck_availability_end_after_start"),
        CheckConstraint(
            "day_of_week >= 0 AND day_of_week <= 6", name="ck_availability_day_of_week_range"
        ),
        Index("ix_availability_tutor_day", "tutor_profile_id", "day_of_week"),
    )
