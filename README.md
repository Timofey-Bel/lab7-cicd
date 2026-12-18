# Лабораторная работа №7: Автоматизация сборки и тестирования

## Описание
CI/CD пайплайн для автоматизации сборки и тестирования backend приложения из лабораторной работы №6.

## Структура проекта
```
lab7-cicd/
├── .github/
│   └── workflows/
│       ├── regression.yml          # Регрессионные тесты для PR
│       ├── tests.yml               # Полное тестирование при пуше в main
│       └── build-and-delivery.yml  # Сборка и доставка образа в Docker Hub
├── backend/                        # Backend приложение (из lab6)
│   ├── src/
│   ├── Dockerfile
│   └── pyproject.toml
├── tests/
│   └── test_user.py                # Регрессионные тесты
├── Dockerfile                      # Dockerfile для CI/CD
├── requirements.txt                # Зависимости для тестирования
└── README.md
```

## CI/CD Pipeline

### Workflows

1. **Regression test** (`regression.yml`)
   - Запускается при создании Pull Request в главную ветку
   - Выполняет регрессионное тестирование (`tests/test_user.py`)
   - Блокирует PR при провале тестов

2. **Full tests** (`tests.yml`)
   - Запускается при пуше в главную ветку
   - Выполняет все тесты из папки `tests/`
   - Запускает следующий workflow при успехе

3. **Build and Delivery** (`build-and-delivery.yml`)
   - Запускается после успешного завершения Full tests
   - Собирает Docker образ приложения
   - Публикует образ в Docker Hub с тегом `latest`

## Используемые технологии
- **GitHub Actions** - CI/CD платформа
- **Docker Hub** - реестр Docker образов
- **Python 3.12** - язык программирования
- **FastAPI** - веб-фреймворк
- **pytest** - фреймворк для тестирования

## Требования
- Аккаунт на Docker Hub
- GitHub репозиторий с настроенными секретами:
  - `DOCKERHUB_USERNAME` (переменная)
  - `DOCKERHUB_TOKEN` (секрет)

## Использование

### Запуск тестов локально
```bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск всех тестов
python -m pytest tests/ -v

# Запуск регрессионных тестов
python -m pytest tests/test_user.py -v
```

### Работа с Docker образом
```bash
# Сборка образа локально
docker build -t my-app:latest .

# Запуск контейнера
docker run -p 8080:8080 my-app:latest

# Запуск образа из Docker Hub
docker run -p 8080:8080 yourusername/my-app:latest
```

## Workflow процесс

### Работа в главной ветке
1. Разработчик пушит изменения в `main`
2. Запускается workflow **Full tests**
3. При успехе тестов запускается **Build and Delivery**
4. Docker образ публикуется в Docker Hub

### Работа через Pull Request
1. Разработчик создает ветку `dev` и вносит изменения
2. Создается Pull Request из `dev` в `main`
3. Автоматически запускается **Regression test**
4. PR блокируется, если тесты не проходят
5. После успеха тестов PR можно влить в main

## Защита ветки
Для автоматической блокировки PR при провале тестов необходимо:
1. Settings → Branches
2. Добавить правило защиты для ветки `main`
3. Включить "Require status checks to pass before merging"
4. Выбрать workflow "Regression test"

## Авторы
Лабораторная работа №7 по курсу DevOps
Test GitHub Actions
