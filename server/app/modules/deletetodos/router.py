import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.deletetodos.services import delete_todo

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/todos", tags=["todos"])


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_todo(
    todo_id: int,
    db: Session = Depends(get_db),
) -> None:
    if not delete_todo(db, todo_id):
        raise HTTPException(status_code=404, detail="To-do not found")

    logger.info("Deleted to-do id=%s", todo_id)
