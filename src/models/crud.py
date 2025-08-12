from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.sample_models import Todo

def create_todo(db: Session, *, title: str) -> Todo:
    todo = Todo(title=title, completed=False)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

def list_todos(db: Session) -> List[Todo]:
    return db.query(Todo).order_by(Todo.created_at.asc()).all()

def get_todo(db: Session, todo_id: str) -> Optional[Todo]:
    return db.get(Todo, todo_id)

def update_todo(db: Session, todo_id: str, *, title=None, completed=None) -> Optional[Todo]:
    todo = db.get(Todo, todo_id)
    if not todo:
        return None
    if title is not None:
        todo.title = title
    if completed is not None:
        todo.completed = completed
    todo.updated_at = datetime.now()
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

def delete_todo(db: Session, todo_id: str) -> bool:
    todo = db.get(Todo, todo_id)
    if not todo:
        return False
    db.delete(todo)
    db.commit()
    return True

