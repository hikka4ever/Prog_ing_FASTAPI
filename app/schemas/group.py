from pydantic import BaseModel
from typing import List, Optional
# Импорт схемы ответа для студента, используемой в схеме ответа для группы
from app.schemas.student import StudentResponse


# Базовый класс для определения общих полей группы
class GroupBase(BaseModel):
    # Название группы (обязательное поле)
    name: str


# Схема для создания новой группы
# Наследует GroupBase
class GroupCreate(GroupBase):
    pass


# Схема ответа для группы
# Используется при возврате данных группы клиенту
class GroupResponse(GroupBase):
    # Уникальный идентификатор группы (добавляется после создания в БД)
    id: int
    # Список студентов, принадлежащих к этой группе.
    # Использует схему StudentResponse для каждого элемента.
    # Инициализируется пустым списком по умолчанию.
    students: List[StudentResponse] = []

    # Конфигурация модели Pydantic
    model_config = {"from_attributes": True}
    # Позволяет модели быть созданной из атрибутов объекта ORM
