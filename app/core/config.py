from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """
    Класс для хранения настроек приложения,
    которые могут быть загружены из переменных окружения.

    Использует BaseSettings из pydantic_settings для автоматического считывания
    переменных с соответствующими именами.
    """
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432  # Значение по умолчанию для порта PostgreSQL

    @property
    def DATABASE_URL(self) -> str:
        """
        Формирует URL для подключения к базе данных PostgreSQL.

        Использует атрибуты класса для создания строки подключения в формате
        "postgresql+psycopg2://user:password@host:port/dbname".
        """
        return f"postgresql+psycopg2://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    model_config = {
        # Указывает Pydantic загружать переменные из файла .env
        "env_file": ".env",
        "env_file_encoding": "utf-8"
    }


@lru_cache
def get_settings() -> Settings:
    """
    Возвращает экземпляр класса настроек (Settings).

    Использует декоратор lru_cache для кэширования результата,
    обеспечивая создание только одного экземпляра
    настроек за время работы приложения.
    """
    return Settings()
