FROM python:3.12

WORKDIR /app

RUN pip install --no-cache-dir pdm

COPY pyproject.toml pdm.lock ./
COPY src ./src
COPY README.md ./README.md

RUN pdm install --prod

ENTRYPOINT ["pdm", "run", "python", "-m", "user_backend"]
