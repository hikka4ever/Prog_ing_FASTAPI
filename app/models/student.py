from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from typing import Optional


# Определение модели Student, наследуемой от Base.
class Student(Base):
    # Указание имени таблицы в базе данных.
    __tablename__ = "students"

    # Столбец для уникального идентификатора студента (первичный ключ).
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # Столбец для имени студента (обязательное поле).
    name: Mapped[str] = mapped_column(String, nullable=False)

    # Столбец для возраста студента (обязательное поле).
    age: Mapped[int] = mapped_column(Integer, nullable=False)

    # Столбец для внешнего ключа, связывающего студента с группой.
    # Может быть NULL, что означает,
    # что студент может не принадлежать к группе.
    group_id: Mapped[Optional[int]] = mapped_column(Integer,
                                                    ForeignKey("groups.id"),
                                                    nullable=True
                                                    )

    # Определение отношения (relationship) с моделью Group.
    # Позволяет получить объект Group через атрибут 'group'.
    # 'back_populates' указывает на обратную связь в модели Group.
    group: Mapped[Optional["Group"]] = relationship("Group",
                                                    back_populates="students"
                                                    )
