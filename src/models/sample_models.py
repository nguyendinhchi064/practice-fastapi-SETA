from datetime import datetime
import uuid
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Boolean, Column, DateTime, String
# from src.utils.database import Base  # ==> this is for SQLite
from src.utils.db_utils import Base

# ==> this is for SQLite
# class Todo(Base):
#     __tablename__ = "todos"

#     id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
#     title: Mapped[str] = mapped_column(String, nullable=False)
#     completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
#     created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
#     updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)

class Todo(Base):
    __tablename__ = "todos"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    completed = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.now)
    updated_at = Column(DateTime, nullable=False, default=datetime.now)
