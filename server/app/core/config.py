from functools import lru_cache
from pathlib import Path

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):

    APP_NAME: str = "To-Do API"
    APP_VERSION: str = "1.0.0"
    FRONTEND_URL: str
    DEBUG: bool = False

    DATABASE_URL: SecretStr
    DATABASE_NAME: str

    DB_POOL_SIZE: int = Field(default=10, ge=1)
    DB_MAX_OVERFLOW: int = Field(default=20, ge=0)
    DB_POOL_TIMEOUT: int = Field(default=30, ge=1)
    DB_POOL_RECYCLE: int = Field(default=1800, ge=1)

    CREATE_DATABASE: bool = False

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    @model_validator(mode="after")
    def validate_database(self):
        from sqlalchemy.engine import make_url

        url = make_url(self.DATABASE_URL.get_secret_value())

        if url.database != self.DATABASE_NAME:
            raise ValueError(
                "DATABASE_NAME must match DATABASE_URL database"
            )

        if url.drivername != "mysql+pymysql":
            raise ValueError("Only mysql+pymysql is supported")

        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


settings = get_settings()