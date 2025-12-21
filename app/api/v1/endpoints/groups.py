from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.services.group_service import create_group, get_group, get_groups, delete_group
from app.schemas.group import GroupCreate, GroupResponse

# Создаем экземпляр маршрутизатора FastAPI
# для определения эндпоинтов, связанных с группами
router = APIRouter()


# Определение эндпоинта для создания новой группы (HTTP POST)
@router.post(
    "/",  # URL-путь
    response_model=GroupResponse,  # Модель ответа при успешном выполнении
    description="Создает новую группу."
)
def create_group_endpoint(
    # Название группы, извлекается из параметра запроса (query parameter)
    name: str = Query(
        ...,
        description="Название новой группы"
    ),
    # Сессия базы данных, внедряется с помощью зависимости get_db
    db: Session = Depends(get_db)
):
    """
    Обрабатывает запрос на создание новой группы.

    Принимает название группы в качестве параметра запроса,
    создает объект GroupCreate и
    вызывает сервисную функцию для сохранения в БД.
    """
    # Создаем объект GroupCreate, используя переданное имя
    group_in = GroupCreate(name=name)
    # Вызываем функцию сервиса для создания группы в базе данных
    return create_group(db, group_in)


# Определение эндпоинта для получения группы по ID (HTTP GET)
@router.get(
    "/{group_id}",  # URL-путь с параметром пути
    response_model=GroupResponse,  # Модель ответа (включает студентов)
    description="Получает информацию о конкретной группе по ее ID, "
                "включая список студентов."
)
def read_group(
    # Уникальный идентификатор группы,
    # извлекается из параметра пути (path parameter)
    group_id: int = Path(
        ...,
        description="Уникальный идентификатор группы"
    ),
    # Сессия базы данных
    db: Session = Depends(get_db)
):
    """
    Обрабатывает запрос на получение информации о группе.

    Возвращает объект группы, если он найден, или вызывает HTTPException 404.
    """
    # Вызываем сервисную функцию для получения группы
    group = get_group(db, group_id)
    # Проверяем, найдена ли группа
    if not group:
        # Если группа не найдена, генерируем HTTP-исключение 404
        raise HTTPException(
            status_code=404,
            detail="Group not found"
        )
    # Возвращаем найденную группу
    return group


# Определение эндпоинта для получения списка всех групп (HTTP GET)
@router.get(
    "/",
    response_model=list[GroupResponse],
    description="Получает список всех групп."
)
def read_groups(
    # Сессия базы данных
    db: Session = Depends(get_db)
):
    """
    Обрабатывает запрос на получение списка всех групп.

    Возвращает список всех групп, каждая из которых включает список студентов.
    """
    # Вызываем сервисную функцию для получения всех групп
    return get_groups(db)


# Определение эндпоинта для удаления группы по ID (HTTP DELETE)
@router.delete(
    "/{group_id}",
    description="Удаляет группу по ее ID."
)
def delete_group_endpoint(
    # Уникальный идентификатор группы для удаления
    group_id: int = Path(
        ...,
        description="Уникальный идентификатор группы для удаления"
    ),
    # Сессия базы данных
    db: Session = Depends(get_db)
):
    """
    Обрабатывает запрос на удаление группы.

    Удаляет группу по ID и возвращает сообщение об успехе
    или HTTPException 404.
    """
    # Вызываем сервисную функцию для удаления группы
    group = delete_group(db, group_id)
    # Проверяем, была ли группа найдена и удалена
    if not group:
        # Если группа не найдена (и, следовательно, не удалена), генерируем 404
        raise HTTPException(
            status_code=404,
            detail="Group not found"
        )
    # Возвращаем подтверждение удаления
    return {"detail": "Group deleted"}
