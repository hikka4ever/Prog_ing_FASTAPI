from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from typing import List


# Определение модели ORM для представления таблицы "groups" в базе данных.
# Наследуется от 'Base', что связывает ее с декларативной системой SQLAlchemy.
class Group(Base):
    __tablename__ = "groups"

    # Столбец для уникального идентификатора группы.
    # Является первичным ключом и индексируется для быстрого поиска.
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # Столбец для названия группы.
    # Требуется уникальное значение (unique=True)
    # и не может быть пустым (nullable=False).
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    # Определяет связь между 'Group' и 'Student'.
    # 'Group' может иметь список связанных объектов 'Student'.
    students: Mapped[List["Student"]] = relationship(
        "Student",
        # Указывает на атрибут обратной связи в модели 'Student'.
        back_populates="group",
        # Определяет каскадные операции.
        cascade="all, delete-orphan"
    )
