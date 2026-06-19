from sqlalchemy import Column, Integer, String

from src.database import Base


class Task(Base):
    """User model for SQL database."""

    __tablename__ = "tasks"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True,
    )
    title = Column(
        String(255), unique=True, index=True, nullable=False
    )
    priority = Column(String(255), nullable=False)
    employee_id = Column(Integer, nullable=False)
    

    
