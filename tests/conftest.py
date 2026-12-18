"""Pytest fixtures: run the FastAPI backend against an isolated SQLite database."""

import importlib
import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Settings are created when the backend package is imported. These placeholders
# are used only during tests; the PostgreSQL Database class is replaced below.
os.environ.setdefault("DB_ADDR", "127.0.0.1")
os.environ.setdefault("DB_USER", "test")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("DB_PORT", "5432")
os.environ.setdefault("DB_NAME", "test_db")

BACKEND_SRC = Path(__file__).resolve().parents[1] / "backend" / "src"
if str(BACKEND_SRC) not in sys.path:
    sys.path.insert(0, str(BACKEND_SRC))

from user_backend.__main__ import app  # noqa: E402
from user_backend.models.base import Base  # noqa: E402
from user_backend.models.user import User  # noqa: E402

user_router = importlib.import_module("user_backend.routers.user")


@pytest.fixture
def client(monkeypatch):
    """Provide a clean in-memory database and two initial users per test."""
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    test_session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    class TestDatabase:
        def __enter__(self):
            self.session = test_session()
            return self.session

        def __exit__(self, exc_type, exc_value, traceback):
            try:
                if exc_type is not None:
                    self.session.rollback()
                else:
                    self.session.commit()
            finally:
                self.session.close()
            return False

    # Route handlers use Database directly. Replace it with the test database.
    monkeypatch.setattr(user_router, "Database", TestDatabase)

    with test_session() as db:
        db.add_all(
            [
                User(id=1, name="Ivan Ivanov", age=20, male=True),
                User(id=2, name="Petr Petrov", age=21, male=True),
            ]
        )
        db.commit()

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        Base.metadata.drop_all(bind=engine)
        engine.dispose()
