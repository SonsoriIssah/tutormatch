"""Declarative base for all SQLAlchemy models. Owner: database."""
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Shared declarative base. Every model in app/models/ inherits from this."""
    pass
