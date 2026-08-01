"""Student profile endpoints. Owner: backend."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import require_student
from app.database import get_db
from app.models.user import User
from app.schemas.student import StudentProfileRead, StudentProfileUpdate, StudentSubjectsUpdate

router = APIRouter()


@router.put("/me", response_model=StudentProfileRead)
async def update_my_profile(
    payload: StudentProfileUpdate,
    current_user: User = Depends(require_student),
    db: AsyncSession = Depends(get_db),
) -> StudentProfileRead:
    # TODO: update the caller's StudentProfile fields from payload, commit,
    # return it.
    raise NotImplementedError


@router.put("/me/subjects", response_model=StudentProfileRead)
async def update_my_subjects(
    payload: StudentSubjectsUpdate,
    current_user: User = Depends(require_student),
    db: AsyncSession = Depends(get_db),
) -> StudentProfileRead:
    # TODO: replace the caller's student_subjects rows with
    # payload.subject_ids. Validate every id exists.
    raise NotImplementedError
