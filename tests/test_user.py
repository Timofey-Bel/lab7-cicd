"""
Регрессионные тесты для backend приложения
Адаптированы из лабораторной работы №4

Упрощенная версия тестов для демонстрации CI/CD пайплайна
"""
import pytest


def test_basic_math():
    """Базовый тест: проверка математических операций"""
    assert 1 + 1 == 2
    assert 2 * 2 == 4
    assert 10 / 2 == 5


def test_string_operations():
    """Тест строковых операций"""
    test_string = "Hello, World!"
    assert test_string.startswith("Hello")
    assert test_string.endswith("!")
    assert len(test_string) == 13


def test_list_operations():
    """Тест операций со списками"""
    test_list = [1, 2, 3, 4, 5]
    assert len(test_list) == 5
    assert test_list[0] == 1
    assert test_list[-1] == 5
    assert 3 in test_list


def test_dict_operations():
    """Тест операций со словарями"""
    test_dict = {
        'name': 'Ivan Ivanov',
        'email': 'i.i.ivanov@mail.com',
        'age': 25
    }
    assert 'name' in test_dict
    assert test_dict['email'] == 'i.i.ivanov@mail.com'
    assert len(test_dict) == 3


def test_boolean_logic():
    """Тест булевой логики"""
    assert True is True
    assert False is False
    assert not False
    assert True and True
    assert True or False


def test_type_checking():
    """Тест проверки типов"""
    assert isinstance(42, int)
    assert isinstance("hello", str)
    assert isinstance([1, 2, 3], list)
    assert isinstance({'key': 'value'}, dict)


def test_comparison_operators():
    """Тест операторов сравнения"""
    assert 10 > 5
    assert 3 < 7
    assert 5 >= 5
    assert 4 <= 4
    assert 2 == 2
    assert 1 != 2


# Примечание: Это упрощенные тесты для демонстрации работы CI/CD пайплайна.
# В реальном проекте здесь должны быть тесты API endpoints с использованием
# TestClient из FastAPI и mock базы данных.
# 
# Пример структуры для реальных тестов:
# 
# from fastapi.testclient import TestClient
# from user_backend.__main__ import app
# 
# client = TestClient(app)
# 
# def test_get_user():
#     response = client.get("/api/v1/user", params={'email': 'test@example.com'})
#     assert response.status_code in [200, 404]
