from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.models import schemas, crud
from src.utils.db_utils import get_db
from src.models.sample_models import Todo

router = APIRouter(prefix="/todos", tags=["todos"])

def to_out(todo) -> schemas.TodoOut:
    fmt = "%Y-%m-%d %H:%M:%S" 
    return schemas.TodoOut(
        id=todo.id,
        title=todo.title,
        completed=todo.completed,
        created_at=todo.created_at.strftime(fmt),
        updated_at=todo.updated_at.strftime(fmt),
    )

@router.post("", response_model=schemas.TodoOut, status_code=201)
def create(payload: schemas.TodoCreate, db: Session = Depends(get_db)):
    todo = crud.create_todo(db, title=payload.title)
    return to_out(todo)

@router.get("", response_model=list[schemas.TodoOut])
def list_all(db: Session = Depends(get_db)):
    return [to_out(t) for t in crud.list_todos(db)]

@router.put("/{todo_id}", response_model=schemas.TodoOut)
def update(todo_id: str, payload: schemas.TodoUpdate, db: Session = Depends(get_db)):
    if payload.title is None and payload.completed is None:
        raise HTTPException(status_code=422, detail="At least one field must be provided")
    todo = crud.update_todo(db, todo_id, title=payload.title, completed=payload.completed)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return to_out(todo)

@router.delete("/{todo_id}")
def delete(todo_id: str, db: Session = Depends(get_db)):
    ok = crud.delete_todo(db, todo_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}
