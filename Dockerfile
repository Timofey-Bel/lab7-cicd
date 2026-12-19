FROM python:3.12

WORKDIR /app

# Copy the backend package metadata and source code.
COPY backend/pyproject.toml backend/pdm.lock ./
COPY backend/src ./src
COPY backend/README.md ./README.md

# Install the application and its production dependencies.
RUN pip install --no-cache-dir pdm \
    && pdm install --prod

ENV SERVER_ADDR=0.0.0.0 \
    SERVER_PORT=8080

EXPOSE 8080

ENTRYPOINT ["pdm", "run", "python", "-m", "user_backend"]
