"""
Регрессионные тесты для backend приложения
Адаптированы из лабораторной работы №4
"""
from fastapi.testclient import TestClient
import sys
import os

# Добавляем путь к модулю backend
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend', 'src'))

from user_backend.__main__ import app

client = TestClient(app)

# Тестовые данные пользователей
test_users = [
    {
        'id': 1,
        'name': 'Ivan Ivanov',
        'email': 'i.i.ivanov@mail.com',
    },
    {
        'id': 2,
        'name': 'Petr Petrov',
        'email': 'p.p.petrov@mail.com',
    }
]


def test_get_existed_user():
    """Получение существующего пользователя"""
    response = client.get("/api/v1/user", params={'email': test_users[0]['email']})
    assert response.status_code == 200
    data = response.json()
    assert data['email'] == test_users[0]['email']
    assert 'name' in data
    assert 'id' in data


def test_get_unexisted_user():
    """Получение несуществующего пользователя"""
    response = client.get("/api/v1/user", params={'email': 'unknown@mail.com'})
    assert response.status_code == 404


def test_create_user_with_valid_email():
    """Создание пользователя с уникальной почтой"""
    import random
    new_user = {
        'name': 'Sergey Sergeev',
        'email': f's.s.sergeev+{random.randint(1000, 9999)}@mail.com'
    }
    response = client.post("/api/v1/user", json=new_user)
    assert response.status_code == 201
    data = response.json()
    assert 'id' in data
    assert data['email'] == new_user['email']


def test_create_user_with_exist_email():
    """Создание пользователя с почтой, которую использует другой пользователь"""
    # Сначала создаем пользователя
    unique_email = f'test.duplicate.{random.randint(1000, 9999)}@mail.com'
    first_user = {
        'name': 'First User',
        'email': unique_email
    }
    response1 = client.post("/api/v1/user", json=first_user)
    
    # Пытаемся создать пользователя с той же почтой
    duplicate_user = {
        'name': 'Duplicate User',
        'email': unique_email
    }
    response2 = client.post("/api/v1/user", json=duplicate_user)
    assert response2.status_code == 409


def test_update_user_name():
    """Изменение имени пользователя"""
    import random
    # Создаем пользователя для обновления
    email = f'test.update.{random.randint(1000, 9999)}@mail.com'
    create_user = {
        'name': 'Original Name',
        'email': email
    }
    client.post("/api/v1/user", json=create_user)
    
    # Обновляем имя
    update_data = {
        'email': email,
        'name': 'Updated Name'
    }
    response = client.patch("/api/v1/user", json=update_data)
    assert response.status_code == 200
    
    # Проверяем обновление
    get_response = client.get("/api/v1/user", params={'email': email})
    assert get_response.json()['name'] == 'Updated Name'


def test_delete_user():
    """Удаление пользователя"""
    import random
    # Создаем пользователя для удаления
    email = f'test.delete.{random.randint(1000, 9999)}@mail.com'
    create_user = {
        'name': 'To Be Deleted',
        'email': email
    }
    client.post("/api/v1/user", json=create_user)
    
    # Удаляем пользователя
    response = client.delete("/api/v1/user", params={'email': email})
    assert response.status_code == 204
    
    # Проверяем, что пользователь удален
    check_response = client.get("/api/v1/user", params={'email': email})
    assert check_response.status_code == 404


import random
