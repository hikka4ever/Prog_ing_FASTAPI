from sqlalchemy.orm import Session
from app.models.student import Student
from app.schemas.student import StudentCreate


# Создаёт новую запись о студенте в базе данных.
def create_student(db: Session, student_in: StudentCreate) -> Student:
    """
    Создаёт запись студента на основе данных из pydantic-схемы.

    :param db: Сессия базы данных SQLAlchemy.
    :param student_in: Схема Pydantic с данными для создания студента.
    :return: Созданный объект SQLAlchemy модели Student.
    """
    # Создание экземпляра модели SQLAlchemy из данных Pydantic схемы
    db_student = Student(**student_in.model_dump())

    # Добавление нового объекта в сессию
    db.add(db_student)

    # Сохранение изменений в базе данных
    db.commit()

    # Обновление объекта для получения сгенерированного ID и других данных
    db.refresh(db_student)

    return db_student


# Получает студента по его ID.
def get_student(db: Session, student_id: int) -> Student | None:
    """
    Получает одного студента по его уникальному идентификатору.

    :param db: Сессия базы данных SQLAlchemy.
    :param student_id: ID студента для поиска.
    :return: Объект Student или None, если студент не найден.
    """
    # Выполнение запроса: найти первого студента с указанным ID
    return db.query(Student).filter(Student.id == student_id).first()


# Получает список студентов с пагинацией.
def get_students(
        db: Session,
        skip: int = 0,
        limit: int = 100
) -> list[Student]:
    """
    Получает список студентов с возможностью пагинации.

    :param db: Сессия базы данных SQLAlchemy.
    :param skip: Количество пропускаемых записей (смещение).
    :param limit: Максимальное количество возвращаемых записей.
    :return: Список объектов Student.
    """
    # Выполнение запроса: получить все записи с учётом смещения и лимита
    return db.query(Student).offset(skip).limit(limit).all()


# Удаляет студента по его ID.
def delete_student(db: Session, student_id: int) -> Student | None:
    """
    Удаляет студента по его уникальному идентификатору.

    :param db: Сессия базы данных SQLAlchemy.
    :param student_id: ID студента для удаления.
    :return: Удалённый объект Student или None, если студент не найден.
    """
    # Поиск студента
    student = get_student(db, student_id)

    # Если студент найден, удаляем его
    if student:
        db.delete(student)
        db.commit()  # Фиксация изменений

    return student
