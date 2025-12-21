from fastapi import FastAPI
from app.db.base import create_tables
from app.api.v1.router import api_router

# Создание экземпляра приложения FastAPI
# Устанавливаем заголовок (title) для документации
app = FastAPI(title="Students API")

# Подключение маршрутизатора API (Router), который содержит все эндпоинты
# Маршруты будут доступны по корневому пути (например, /v1/students)
app.include_router(api_router)


# Декоратор для регистрации функции,
# которая должна быть выполнена при запуске приложения
@app.on_event("startup")
def on_startup():
    # Вызов функции для создания необходимых таблиц в базе данных
    create_tables()
