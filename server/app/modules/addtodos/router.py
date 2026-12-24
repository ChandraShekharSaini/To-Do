import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.addtodos.schemas import TodoCreate, TodoRead
from app.modules.addtodos.services import save_todo

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/save", tags=["todos"])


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

