"""Auth endpoints: register, login, refresh, me. Owner: backend."""
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user
from app.database import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, RefreshRequest, RegisterRequest, TokenResponse
from app.schemas.user import UserRead

router = APIRouter()


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterRequest, db: AsyncSession = Depends(get_db)) -> UserRead:
    # TODO: check email uniqueness (case-insensitive), hash password via
    # core.security.hash_password, create User (+ empty TutorProfile or
    # StudentProfile matching payload.role), commit, return it.
    # Raise ConflictError (409) on duplicate email.
    raise NotImplementedError


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest, db: AsyncSession = Depends(get_db)) -> TokenResponse:
    # TODO: look up User by email (case-insensitive), verify password with
    # core.security.verify_password, raise UnauthorizedError on mismatch,
    # issue access + refresh tokens via core.security.create_token.
    raise NotImplementedError


@router.post("/refresh", response_model=TokenResponse)
async def refresh(payload: RefreshRequest, db: AsyncSession = Depends(get_db)) -> TokenResponse:
    # TODO: decode payload.refresh_token, verify type == "refresh" and not
    # expired, confirm the user still exists and is active, issue a new
    # access + refresh token pair.
    raise NotImplementedError


@router.get("/me", response_model=UserRead)
async def me(current_user: User = Depends(get_current_user)) -> UserRead:
    # TODO: return the authenticated user. get_current_user already loaded
    # it — this just needs to serialize it.
    raise NotImplementedError
