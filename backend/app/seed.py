"""Dev-data seed script. Owner: backend.

Run with: python -m app.seed
Populates a handful of subjects, tutors, students, availability blocks, and
bookings so the frontend has something to render against locally.
"""
import asyncio

from app.database import AsyncSessionLocal

SUBJECT_NAMES = [
    "Mathematics",
    "English Language",
    "Physics",
    "Chemistry",
    "Biology",
    "Computer Science",
]


async def seed() -> None:
    async with AsyncSessionLocal() as db:
        # TODO: insert SUBJECT_NAMES as Subject rows (skip ones that already
        # exist), then create a few TutorProfile + StudentProfile users with
        # hashed passwords (see core.security.hash_password), attach
        # subjects, add sample Availability blocks, and a couple of sample
        # Bookings in different statuses. Commit at the end.
        raise NotImplementedError


if __name__ == "__main__":
    asyncio.run(seed())
