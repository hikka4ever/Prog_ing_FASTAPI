from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.core.config import get_settings

# Получаем настройки приложения, включая URL базы данных
settings = get_settings()

# Создаем движок SQLAlchemy для подключения к базе данных
# settings.DATABASE_URL содержит строку подключения
# echo=False отключает вывод SQL-запросов в консоль
engine = create_engine(settings.DATABASE_URL, echo=False)

# Создаем настроенный класс Session:
# autocommit=False: сессия не будет автоматически
# фиксировать изменения после каждой операции.
# autoflush=False: сессия не будет автоматически
# отправлять запросы INSERT/UPDATE/DELETE в БД перед SELECT.
# bind=engine: связываем эту сессию с нашим движком базы данных.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Базовый класс для всех декларативных моделей.
class Base(DeclarativeBase):
    pass


# Импортируем модели ORM (классы Student, Group)
# Это необходимо для того, чтобы Base.metadata "узнал" о них,
# прежде чем вызывать Base.metadata.create_all().
# Импорт размещен здесь, чтобы избежать циклического импорта,
# так как модели обычно импортируют Base.
from app.models import Student, Group


# Функция для создания всех таблиц в базе данных, определенных в Base.metadata.
# Используется, например, при первом запуске приложения.
def create_tables():
    Base.metadata.create_all(bind=engine)
