"""SQLAlchemy model package. Owner: database.

Re-exports every model so `from app.models import User, TutorProfile, ...`
works, and so Alembic autogenerate sees the full metadata when this package
is imported.
"""
from app.models.base import Base
from app.models.user import User, UserRole
from app.models.subject import Subject
from app.models.tutor import TutorProfile, tutor_subjects
from app.models.student import StudentProfile, student_subjects
from app.models.availability import Availability
from app.models.booking import Booking, BookingStatus

__all__ = [
    "Base",
    "User",
    "UserRole",
    "Subject",
    "TutorProfile",
    "tutor_subjects",
    "StudentProfile",
    "student_subjects",
    "Availability",
    "Booking",
    "BookingStatus",
]
