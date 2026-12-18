from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BACKEND_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    SERVER_ADDR: str = "0.0.0.0"
    SERVER_PORT: int = 8080

    DB_ADDR: str
    DB_USER: str
    DB_PASSWORD: str
    DB_PORT: int = 5432
    DB_NAME: str


settings = Settings()
