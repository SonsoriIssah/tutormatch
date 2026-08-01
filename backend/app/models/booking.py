"""Booking model. Owner: database.

Double-booking prevention: beyond the application-level checks in
app/services/booking_service.py, the DB itself enforces no two active
(pending/confirmed) bookings for the same tutor can overlap in time, via a
PostgreSQL exclusion constraint. See docs/DATABASE.md for the full
rationale; the constraint is created in the Alembic migration (it needs the
btree_gist extension) rather than expressed purely through the ORM.
"""
import enum
import uuid
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Index, Text, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class BookingStatus(str, enum.Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    DECLINED = "declined"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    tutor_profile_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("tutor_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    student_profile_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("student_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    subject_id: Mapped[int] = mapped_column(
        ForeignKey("subjects.id", ondelete="RESTRICT"), nullable=False
    )
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    ends_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    status: Mapped[BookingStatus] = mapped_column(
        Enum(BookingStatus, name="booking_status", native_enum=True),
        nullable=False,
        default=BookingStatus.PENDING,
    )
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )

    tutor_profile: Mapped["TutorProfile"] = relationship(back_populates="bookings")
    student_profile: Mapped["StudentProfile"] = relationship(back_populates="bookings")
    subject: Mapped["Subject"] = relationship()

    __table_args__ = (
        CheckConstraint("ends_at > starts_at", name="ck_bookings_end_after_start"),
        Index("ix_bookings_tutor_starts_at", "tutor_profile_id", "starts_at"),
        Index("ix_bookings_student_starts_at", "student_profile_id", "starts_at"),
        # ck_bookings_no_overlap (EXCLUDE USING gist) is added in the initial
        # Alembic migration — see docs/DATABASE.md.
    )
