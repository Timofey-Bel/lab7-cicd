"""
Конфигурация pytest для тестов
"""
import sys
import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Добавляем путь к backend модулю
backend_path = Path(__file__).parent.parent / "backend" / "src"
sys.path.insert(0, str(backend_path))

from user_backend.__main__ import app


@pytest.fixture
def client():
    """Фикстура FastAPI TestClient"""
    return TestClient(app)
