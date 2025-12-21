from fastapi import APIRouter
from app.api.v1.endpoints.students import router as students_router
from app.api.v1.endpoints.groups import router as groups_router


# Все маршруты, присоединенные к этому роутеру, будут иметь префикс "/api/v1".
api_router = APIRouter(prefix="/api/v1")

# Подключение роутера студентов к главному роутеру.
# Маршруты студентов будут доступны по пути "/api/v1/students"
# и будут сгруппированы под тегом "students" в документации.
api_router.include_router(
    students_router,
    prefix="/students",
    tags=["students"]
)

# Подключение роутера групп к главному роутеру.
# Маршруты групп будут доступны по пути "/api/v1/groups"
# и будут сгруппированы под тегом "groups" в документации.
api_router.include_router(
    groups_router,
    prefix="/groups",
    tags=["groups"]
)
