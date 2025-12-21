from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import IntegrityError
from app.models.group import Group
from app.models.student import Student
from app.schemas.group import GroupCreate


def create_group(db: Session, group_in: GroupCreate) -> Group:
    """
    Создает новую группу в базе данных.

    :param db: Сессия базы данных SQLAlchemy.
    :param group_in: Схема Pydantic с данными для создания группы.
    :return: Созданный объект группы (Group).
    """
    db_group = Group(**group_in.model_dump())
    db.add(db_group)
    db.commit()
    db.refresh(db_group)
    return db_group


def get_group(db: Session, group_id: int) -> Group | None:
    """
    Получает одну группу по ее ID, включая связанных студентов.

    :param db: Сессия базы данных SQLAlchemy.
    :param group_id: ID искомой группы.
    :return: Объект группы (Group) или None, если группа не найдена.
    """
    # Используем joinedload для жадной загрузки связанных студентов
    return db.query(Group).options(joinedload(Group.students)).filter(Group.id == group_id).first()


def get_groups(db: Session) -> list[Group]:
    """
    Получает список всех групп, включая связанных студентов для каждой.

    :param db: Сессия базы данных SQLAlchemy.
    :return: Список объектов группы (list[Group]).
    """
    # Используем joinedload для жадной загрузки
    # связанных студентов для всех групп
    return db.query(Group).options(joinedload(Group.students)).all()


def delete_group(db: Session, group_id: int) -> Group | None:
    """
    Удаляет группу по ее ID.

    :param db: Сессия базы данных SQLAlchemy.
    :param group_id: ID группы для удаления.
    :return: Удаленный объект группы (Group) или None, если группа не найдена.
    """
    group = get_group(db, group_id)
    if group:
        db.delete(group)
        db.commit()
    return group


def add_student_to_group(
        db: Session,
        student_id: int,
        group_id: int
) -> Student | None:
    """
    Добавляет (присваивает) студента к группе.

    :param db: Сессия базы данных SQLAlchemy.
    :param student_id: ID студента, которого нужно добавить.
    :param group_id: ID группы, к которой нужно добавить студента.
    :return: Обновленный объект студента (Student) или None,
    если студент или группа не найдены.
    """
    student = db.query(Student).filter(Student.id == student_id).first()
    group = db.query(Group).filter(Group.id == group_id).first()
    if student and group:
        # Устанавливаем group_id для студента
        student.group_id = group_id
        db.commit()
        db.refresh(student)
        return student
    return None


def remove_student_from_group(db: Session, student_id: int) -> Student | None:
    """
    Удаляет студента из текущей группы (устанавливает group_id в None).

    :param db: Сессия базы данных SQLAlchemy.
    :param student_id: ID студента для удаления из группы.
    :return: Обновленный объект студента (Student) или None,
    если студент не найден.
    """
    student = db.query(Student).filter(Student.id == student_id).first()
    if student:
        # Устанавливаем group_id в None (удаляем из группы)
        student.group_id = None
        db.commit()
        db.refresh(student)
        return student
    return None


def move_student_to_group(
        db: Session,
        student_id: int,
        new_group_id: int
) -> Student | None:
    """
    Переводит студента в новую группу, меняя его group_id.

    :param db: Сессия базы данных SQLAlchemy.
    :param student_id: ID студента, которого нужно перевести.
    :param new_group_id: ID новой группы.
    :return: Обновленный объект студента (Student) или None,
    если студент или новая группа не найдены.
    """
    student = db.query(Student).filter(Student.id == student_id).first()
    new_group = db.query(Group).filter(Group.id == new_group_id).first()
    if student and new_group:
        student.group_id = new_group_id
        db.commit()
        db.refresh(student)
        return student
    return None
