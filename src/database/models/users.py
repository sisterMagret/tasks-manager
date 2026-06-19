from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from src.database import Base


class Employee(Base):

    __tablename__ = "employees"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True,
    )
    name = Column(String(255), nullable=False)
    is_admin = Column(Boolean, nullable=False, default=False)

    