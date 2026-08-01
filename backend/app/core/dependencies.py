"""FastAPI auth dependencies: current user + role gates. Owner: backend."""
import uuid

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ForbiddenError, UnauthorizedError
from app.core.security import TokenType, decode_token
from app.database import get_db
from app.models.user import User, UserRole

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login", auto_error=False)


async def get_current_user(
    token: str | None = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Resolve the bearer access token to a User row."""
    if token is None:
        raise UnauthorizedError("Not authenticated")

    try:
        payload = decode_token(token)
    except JWTError:
        raise UnauthorizedError("Invalid or expired token")

    if payload.get("type") != TokenType.ACCESS.value:
        raise UnauthorizedError("Invalid token type")

    try:
        user_id = uuid.UUID(payload.get("sub", ""))
    except ValueError:
        raise UnauthorizedError("Invalid token subject")

    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()

    if user is None or not user.is_active:
        raise UnauthorizedError("User not found or inactive")

    return user


async def require_tutor(user: User = Depends(get_current_user)) -> User:
    """Gate a route to tutor accounts only."""
    if user.role != UserRole.TUTOR:
        raise ForbiddenError("Tutor account required")
    return user


async def require_student(user: User = Depends(get_current_user)) -> User:
    """Gate a route to student accounts only."""
    if user.role != UserRole.STUDENT:
        raise ForbiddenError("Student account required")
    return user
