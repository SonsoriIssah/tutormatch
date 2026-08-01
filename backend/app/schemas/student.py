"""Student profile schemas. Owner: backend."""
import uuid

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.subject import SubjectRead


class StudentProfileUpdate(BaseModel):
    level: str | None = Field(default=None, max_length=100)
    bio: str | None = None


class StudentSubjectsUpdate(BaseModel):
    subject_ids: list[int] = Field(min_length=1)


class StudentProfileRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    level: str | None
    bio: str | None
    subjects: list[SubjectRead] = Field(default_factory=list)
