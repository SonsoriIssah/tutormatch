"""Tutor profile model and the tutor<->subject join table. Owner: database."""
import uuid

from sqlalchemy import (
    CHAR,
    Boolean,
    Column,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Table,
    Text,
)
from sqlalchemy.dialects.postgresql import ARRAY, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

tutor_subjects = Table(
    "tutor_subjects",
    Base.metadata,
    Column(
        "tutor_profile_id",
        UUID(as_uuid=True),
        ForeignKey("tutor_profiles.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "subject_id",
        Integer,
        ForeignKey("subjects.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


class TutorProfile(Base):
    __tablename__ = "tutor_profiles"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )
    bio: Mapped[str | None] = mapped_column(Text, nullable=True)
    hourly_rate: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    currency: Mapped[str] = mapped_column(CHAR(3), nullable=False, default="GHS")
    years_experience: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    education: Mapped[str | None] = mapped_column(Text, nullable=True)
    levels_taught: Mapped[list[str]] = mapped_column(
        ARRAY(String), nullable=False, default=list
    )
    is_verified: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    user: Mapped["User"] = relationship(back_populates="tutor_profile")
    subjects: Mapped[list["Subject"]] = relationship(
        secondary=tutor_subjects, backref="tutors"
    )
    availability_blocks: Mapped[list["Availability"]] = relationship(
        back_populates="tutor_profile", cascade="all, delete-orphan"
    )
    bookings: Mapped[list["Booking"]] = relationship(back_populates="tutor_profile")

    __table_args__ = (
        Index("ix_tutor_profiles_hourly_rate", "hourly_rate"),
    )
