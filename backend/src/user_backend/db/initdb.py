from user_backend import models  # noqa: F401 - register ORM models
from user_backend.models.base import Base
from user_backend.db.session import get_engine


def initdb():
    """Create database tables before the API starts."""
    Base.metadata.create_all(bind=get_engine())
