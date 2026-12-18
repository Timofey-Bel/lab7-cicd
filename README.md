# Лабораторная работа №7: CI/CD Pipeline

## Описание проекта
CI/CD пайплайн для Docker-контейнеров из лабораторной работы №6.

## Структура проекта
```
├── backend/           # Python backend приложение
│   ├── Dockerfile
│   ├── src/
│   └── ...
├── nginx/            # Nginx web server
│   ├── Dockerfile
│   ├── nginx.conf
│   └── ...
├── java/             # Java приложение
│   ├── plain.Dockerfile
│   ├── multi-stage.Dockerfile
│   ├── pom.xml
│   └── src/
├── docker-compose.yml # Docker Compose конфигурация
└── .github/workflows/ # GitHub Actions workflows
```

## CI/CD Pipeline

### Workflows
1. **Build Docker Containers** - сборка и публикация Docker-образов в Docker Hub
   - Триггер: push в ветку main или pull request
   - Действия:
     - Сборка backend Python приложения
     - Сборка nginx сервера
     - Сборка Java приложения
     - Тестирование docker-compose конфигурации

### Требования
- Docker Hub аккаунт
- GitHub репозиторий с настроенными секретами:
  - `DOCKERHUB_USERNAME`
  - `DOCKERHUB_TOKEN`

### Настройка
1. Создайте Access Token на Docker Hub
2. Добавьте секреты в GitHub репозиторий
3. При пуше в ветку main автоматически запустится сборка

## Docker образы
После успешной сборки будут созданы следующие образы:
- `yourusername/devops-backend:latest`
- `yourusername/devops-nginx:latest`
- `yourusername/devops-java-app:latest`

## Локальный запуск
```bash
docker compose up -d
```

## Проверка работы
```bash
docker compose ps
curl http://localhost:80
```