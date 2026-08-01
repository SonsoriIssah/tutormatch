"""Subject catalog endpoints. Owner: backend."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.subject import SubjectRead

router = APIRouter()


@router.get("", response_model=list[SubjectRead])
async def list_subjects(db: AsyncSession = Depends(get_db)) -> list[SubjectRead]:
    # TODO: return all subjects, ordered by name. No pagination — the
    # catalog is small and the frontend uses it to populate select inputs.
    raise NotImplementedError
