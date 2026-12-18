# Лабораторная работа №7 — автоматизация сборки и тестирования

Проект основан на backend из лабораторной работы №6. В корне находятся три workflow GitHub Actions, регрессионные тесты и Dockerfile для публикации приложения в Docker Hub.

## Структура

- `.github/workflows/regression.yml` — запуск `tests/test_user.py` при Pull Request в `main`.
- `.github/workflows/tests.yml` — запуск всех тестов при push в `main`.
- `.github/workflows/build-and-delivery.yml` — сборка и публикация Docker-образа после успешного `Full tests`.
- `tests/` — адаптированные тесты API на основе лабораторной №4.
- `backend/` — приложение FastAPI из лабораторной №6.
- `Dockerfile` — сборка образа из корня репозитория.
- `compose.yml` — запуск образа вместе с PostgreSQL для локальной проверки.

## Локальный запуск тестов

Из корня проекта:

```bash
python -m pip install -r requirements.txt
python -m pytest tests/ -v
```

Тесты используют отдельную SQLite-базу в памяти. PostgreSQL для тестового прогона не требуется; приложение не подключается к реальной базе во время тестов.

## Переменные для GitHub Actions

В `Settings → Secrets and variables → Actions` создаются:

- Repository variable `DOCKERHUB_USERNAME` — `nastipro` (или актуальный логин Docker Hub).
- Repository secret `DOCKERHUB_TOKEN` — Docker Hub access token с правами Read & Write.

Токен нельзя помещать в репозиторий или отчёт.

## Docker

Workflow собирает корневой `Dockerfile` и публикует `${DOCKERHUB_USERNAME}/my-app:latest`.

Так как backend требует PostgreSQL, одного `docker run USERNAME/my-app` недостаточно: контейнеру необходимо передать DB-переменные и обеспечить доступность базы. Для локального запуска после публикации образа используется:

```bash
docker compose up -d
```

Проверка API: `http://localhost:8080/docs`.

Остановка:

```bash
docker compose down
```

Удаление также тома БД (все локальные данные будут удалены):

```bash
docker compose down -v
```

## Соответствие лабораторной №4

В лабораторной №4 проверялись получение существующего/отсутствующего пользователя, создание, попытка повторного создания по уникальному email, обновление и удаление. В backend лабораторной №6 модель пользователя уже другая: идентификатор `id`, поля `name`, `age`, `male`; email и ограничение уникальности email отсутствуют. Поэтому тест повторного создания по email напрямую перенести нельзя. Вместо него покрыты выдача списка пользователей и валидация отрицательного возраста; остальные CRUD-сценарии адаптированы к API лабораторной №6.
