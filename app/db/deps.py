from typing import Generator
from sqlalchemy.orm import Session
from app.db.base import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Создает и управляет сессией базы данных (DB session).

    Сессия открывается, передается вызывающей функции (через `yield`),
    а затем **обязательно закрывается** в блоке `finally`,
    независимо от того, произошло ли исключение.

    :return: Генератор, возвращающий объект сессии SQLAlchemy.
    :rtype: Generator[Session, None, None]
    """
    # Создание новой сессии
    db = SessionLocal()
    try:
        # Передача сессии вызывающей функции (например, в FastAPI dependency)
        yield db
    finally:
        # Закрытие сессии после использования или при возникновении исключения
        db.close()
