FROM python:3.12

WORKDIR /app

# Копируем файлы backend
COPY backend/pyproject.toml backend/pdm.lock ./
COPY backend/src ./src
COPY backend/README.md ./README.md

# Устанавливаем PDM и зависимости
RUN pip install --no-cache-dir pdm
RUN pdm install --prod

# Устанавливаем точку входа
ENTRYPOINT ["pdm", "run", "python", "-m", "user_backend"]
