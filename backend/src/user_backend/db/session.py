from functools import lru_cache
from typing import Optional

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import Session, sessionmaker

from user_backend.settings import settings


def _database_url() -> URL:
    return URL.create(
        drivername="postgresql+psycopg2",
        username=settings.DB_USER,
        password=settings.DB_PASSWORD,
        host=settings.DB_ADDR,
        port=settings.DB_PORT,
        database=settings.DB_NAME,
    )


@lru_cache(maxsize=1)
def get_engine():
    """Create the PostgreSQL engine only when the application needs a DB."""
    return create_engine(_database_url(), pool_pre_ping=True)


class Database:
    def __init__(self, url: Optional[str] = None):
        self._engine = create_engine(url, pool_pre_ping=True) if url else get_engine()
        self._maker = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self._engine,
        )
        self._session: Optional[Session] = None

    def __enter__(self) -> Session:
        self._session = self._maker()
        return self._session

    def __exit__(self, exc_type, exc_value, traceback):
        if self._session is None:
            return False
        try:
            if exc_type is not None:
                self._session.rollback()
            else:
                self._session.commit()
        finally:
            self._session.close()
            self._session = None
        return False
