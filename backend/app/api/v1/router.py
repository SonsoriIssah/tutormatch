"""Aggregates all v1 routers under a single APIRouter. Owner: backend."""
from fastapi import APIRouter

from app.api.v1 import auth, bookings, students, subjects, tutors

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(subjects.router, prefix="/subjects", tags=["subjects"])
api_router.include_router(tutors.router, prefix="/tutors", tags=["tutors"])
api_router.include_router(students.router, prefix="/students", tags=["students"])
api_router.include_router(bookings.router, prefix="/bookings", tags=["bookings"])
