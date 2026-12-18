"""
Регрессионные тесты для CI/CD пайплайна
Лабораторная работа №7

Упрощенные тесты для демонстрации работы GitHub Actions
без зависимости от backend и базы данных
"""


def test_addition():
    """Тест сложения"""
    assert 1 + 1 == 2
    assert 5 + 5 == 10
    assert 100 + 200 == 300


def test_subtraction():
    """Тест вычитания"""
    assert 10 - 5 == 5
    assert 100 - 50 == 50
    assert 7 - 3 == 4


def test_multiplication():
    """Тест умножения"""
    assert 2 * 3 == 6
    assert 5 * 5 == 25
    assert 10 * 10 == 100


def test_division():
    """Тест деления"""
    assert 10 / 2 == 5
    assert 100 / 4 == 25
    assert 50 / 10 == 5


def test_strings():
    """Тест строк"""
    name = "DevOps Lab 7"
    assert name.startswith("DevOps")
    assert name.endswith("7")
    assert len(name) == 12
    assert "Lab" in name


def test_lists():
    """Тест списков"""
    users = ["Ivan", "Petr", "Sergey"]
    assert len(users) == 3
    assert users[0] == "Ivan"
    assert "Petr" in users
    users.append("Anna")
    assert len(users) == 4


def test_dictionaries():
    """Тест словарей"""
    user = {
        "name": "Ivan Ivanov",
        "email": "ivan@example.com",
        "age": 25
    }
    assert user["name"] == "Ivan Ivanov"
    assert user["email"] == "ivan@example.com"
    assert "age" in user
    assert len(user) == 3


def test_intentional_failure():
    """
    Этот тест специально провален для демонстрации
    блокировки Pull Request при провале регрессионных тестов
    """
    assert False, "❌ Intentional failure: This test is meant to fail to demonstrate PR blocking"
