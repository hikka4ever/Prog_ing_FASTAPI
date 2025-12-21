from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.services.student_service import create_student, get_student, get_students, delete_student
from app.services.group_service import add_student_to_group, remove_student_from_group, move_student_to_group
from app.schemas.student import StudentCreate, StudentResponse

# Создание экземпляра APIRouter для определения эндпоинтов,
# связанных со студентами
router = APIRouter()


# Эндпоинт для создания нового студента
@router.post(
    "/",
    response_model=StudentResponse,
    description="Создает нового студента."
)
def create_student_endpoint(
    # Получение имени из параметра запроса (query parameter)
    name: str = Query(..., description="Имя нового студента"),
    # Получение возраста из параметра запроса
    age: int = Query(..., description="Возраст нового студента"),
    # Внедрение зависимости сессии базы данных
    db: Session = Depends(get_db)
):
    # Создание объекта данных студента
    student_data = StudentCreate(name=name, age=age)
    # Вызов сервисной функции для создания студента в БД
    return create_student(db, student_data)


# Эндпоинт для получения информации о конкретном студенте
@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    description="Получает детальную информацию о "
                "конкретном студенте по его ID."
)
def read_student(
    # Получение ID студента из параметра пути (path parameter)
    student_id: int = Path(...,
                           description="Уникальный идентификатор студента"),
    # Внедрение зависимости сессии базы данных
    db: Session = Depends(get_db)
):
    # Вызов сервисной функции для получения студента
    student = get_student(db, student_id)
    # Проверка, найден ли студент
    if not student:
        # Если студент не найден, возбуждается исключение HTTP 404
        raise HTTPException(404, "Student not found")
    # Возврат найденного студента
    return student


# Эндпоинт для получения списка всех студентов
@router.get(
    "/",
    response_model=list[StudentResponse],
    description="Получает список всех студентов."
)
def read_students(
    # Параметр для пропуска элементов (для пагинации)
    skip: int = Query(0,
                      description="Количество элементов, "
                                  "которые нужно пропустить"),
    # Параметр для ограничения количества возвращаемых элементов
    limit: int = Query(100,
                       description="Максимальное количество "
                                   "элементов для возврата"),
    # Внедрение зависимости сессии базы данных
    db: Session = Depends(get_db)
):
    # Вызов сервисной функции для получения списка студентов
    return get_students(db, skip, limit)


# Эндпоинт для удаления студента
@router.delete(
    "/{student_id}",
    description="Удаляет студента из базы данных по его ID."
)
def delete_student_endpoint(
    # Получение ID студента из параметра пути
    student_id: int = Path(...,
                           description="Уникальный идентификатор "
                                       "студента для удаления"),
    # Внедрение зависимости сессии базы данных
    db: Session = Depends(get_db)
):
    # Вызов сервисной функции для удаления студента
    student = delete_student(db, student_id)
    # Проверка, был ли студент найден и удален
    if not student:
        # Если студент не найден, возбуждается исключение HTTP 404
        raise HTTPException(404, "Student not found")
    # Возврат сообщения об успешном удалении
    return {"detail": "Student deleted"}


# Эндпоинт для добавления студента в группу
@router.post(
    "/{student_id}/groups/{group_id}",
    description="Добавляет студента в указанную группу, "
                "используя ID студента и ID группы."
)
def add_to_group(
    # Получение ID студента из параметра пути
    student_id: int = Path(...,
                           description="Уникальный идентификатор студента, "
                                       "которого нужно добавить"),
    # Получение ID группы из параметра пути
    group_id: int = Path(...,
                         description="Уникальный идентификатор "
                                     "целевой группы"),
    # Внедрение зависимости сессии базы данных
    db: Session = Depends(get_db)
):
    # Вызов сервисной функции для добавления студента в группу
    student = add_student_to_group(db, student_id, group_id)
    # Проверка, найдены ли студент или группа
    if not student:
        # Если студент или группа не найдены, возбуждается исключение HTTP 404
        raise HTTPException(404, "Student or Group not found")
    # Возврат сообщения об успешном добавлении
    return {"detail": "Student added to group"}


# Эндпоинт для удаления студента из его текущей группы
@router.delete(
    "/{student_id}/group",
    description="Удаляет студента из текущей группы.")
def remove_from_group(
    # Получение ID студента из параметра пути
    student_id: int = Path(...,
                           description="Уникальный идентификатор студента "
                                       "для удаления из группы"),
    # Внедрение зависимости сессии базы данных
    db: Session = Depends(get_db)
):
    # Вызов сервисной функции для удаления студента из группы
    student = remove_student_from_group(db, student_id)
    # Проверка, найден ли студент
    if not student:
        # Если студент не найден, возбуждается исключение HTTP 404
        raise HTTPException(404, "Student not found")
    # Возврат сообщения об успешном удалении из группы
    return {"detail": "Student removed from group"}


# Эндпоинт для перевода студента в новую группу
@router.post(
    "/{student_id}/move/{new_group_id}",
    description="Переводит студента из текущей группы в новую, "
                "используя ID студента и ID новой группы."
)
def move_student_endpoint(
    # Получение ID студента из параметра пути
    student_id: int = Path(...,
                           description="Уникальный идентификатор студента "
                                       "для перемещения"),
    # Получение ID новой группы из параметра пути
    new_group_id: int = Path(...,
                             description="Уникальный идентификатор "
                                         "новой целевой группы"),
    # Внедрение зависимости сессии базы данных
    db: Session = Depends(get_db)
):
    # Вызов сервисной функции для перевода студента в новую группу
    student = move_student_to_group(db, student_id, new_group_id)
    # Проверка, найдены ли студент или новая группа
    if not student:
        # Если студент или группа не найдены, возбуждается исключение HTTP 404
        raise HTTPException(404, "Student or new Group not found")
    # Возврат сообщения об успешном переводе
    return {"detail": "Student moved to new group"}
