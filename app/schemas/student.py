from pydantic import BaseModel
from typing import Optional


# Базовая схема для общих атрибутов студента.
# Определяет общие поля для создания и ответа.
class StudentBase(BaseModel):
    name: str  # Имя студента
    age: int   # Возраст студента


# Схема для создания нового студента.
# Наследует все поля из StudentBase, так как при создании не нужно id.
class StudentCreate(StudentBase):
    pass


# Схема для ответа API, представляющая данные студента.
# Включает уникальный идентификатор и может включать необязательный id группы.
class StudentResponse(StudentBase):
    # Уникальный идентификатор студента
    id: int
    # Необязательный id группы, к которой принадлежит студент
    group_id: Optional[int] = None

    # Конфигурация модели Pydantic.
    # Позволяет модели быть созданной из атрибутов объекта,
    # что полезно при работе с ORM-моделями.
    model_config = {"from_attributes": True}
