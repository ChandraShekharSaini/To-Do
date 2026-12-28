import logging

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.addtodos.schemas import TodoCreate, TodoRead
from app.modules.addtodos.services import delete_todo, save_todo

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/save", tags=["todos"])
todos_router = APIRouter(prefix="/todos", tags=["todos"])


@router.post("", response_model=TodoRead)
def add_todo(
    payload: TodoCreate,
    db: Session = Depends(get_db),
):
    todo = save_todo(db, payload)
    if todo is None:
        raise HTTPException(status_code=404, detail="User not found")
    logger.info("Saved to-do id=%s", todo.id)
    return todo


@todos_router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_todo(
    todo_id: int,
    db: Session = Depends(get_db),
):
    if not delete_todo(db, todo_id):
        raise HTTPException(status_code=404, detail="To-do not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

