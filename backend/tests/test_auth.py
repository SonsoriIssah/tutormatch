"""Auth endpoint tests. Owner: backend."""
import pytest


@pytest.mark.skip(reason="TODO: implement once POST /auth/register is implemented")
async def test_registration_with_duplicate_email_fails(client):
    """Registering twice with the same email (any casing) should return 409
    Conflict on the second attempt, not create a second user."""


@pytest.mark.skip(reason="TODO: implement once POST /auth/login is implemented")
async def test_login_returns_valid_tokens(client):
    """A correct email/password pair should return an access token and a
    refresh token that both decode successfully and carry the right
    `type` claim."""


@pytest.mark.skip(reason="TODO: implement once a protected route exists")
async def test_protected_route_rejects_missing_or_expired_token(client):
    """A request to a protected route (e.g. GET /auth/me) with no
    Authorization header, a malformed token, or an expired token should
    return 401, not 500 or a silent pass-through."""


@pytest.mark.skip(reason="TODO: implement once require_student-gated routes exist")
async def test_tutor_cannot_access_student_only_routes(client):
    """An authenticated tutor hitting a student-only route (e.g.
    PUT /students/me) should get 403, not 401 or 200."""
