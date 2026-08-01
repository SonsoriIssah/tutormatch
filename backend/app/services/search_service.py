"""Tutor search/filtering query. Owner: backend."""
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.tutor import TutorListResponse, TutorSortOption


async def search_tutors(
    db: AsyncSession,
    *,
    subject_id: int | None,
    min_rate,
    max_rate,
    level: str | None,
    day_of_week: int | None,
    q: str | None,
    sort: TutorSortOption,
    page: int,
    page_size: int,
) -> TutorListResponse:
    """Build and run the filtered/sorted/paginated tutor search query.

    Filters (all optional, AND-combined):
      - subject_id: tutor teaches this subject (join tutor_subjects).
      - min_rate / max_rate: tutor_profiles.hourly_rate range.
      - level: tutor_profiles.levels_taught contains this value.
      - day_of_week: tutor has at least one availability row on this day.
      - q: case-insensitive substring match against user.full_name and/or
        tutor_profiles.bio.

    Sort (TutorSortOption): rate_asc, rate_desc, experience_desc, newest.

    Pagination: page (1-indexed), page_size. Return total count alongside
    the page of results so the frontend can render pagination controls.

    TODO: implement per the contract above.
    """
    raise NotImplementedError
