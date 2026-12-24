import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.modules.addtodos.schemas import TodoRead
from app.modules.addtodos.services import get_user_todos
from app.core.database import get_db
from app.modules.users.schemas import UserCreate, UserRead
from app.modules.users.services import create_user

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserRead)
def add_user(
    payload: UserCreate,
    db: Session = Depends(get_db),
):
    try:
        user = create_user(db, payload)
    except IntegrityError as error:
        raise HTTPException(
            status_code=409,
            detail="Username or email already exists",
        ) from error

    logger.info("Created user id=%s", user.id)
    return user


@router.get("/{user_id}/todos", response_model=list[TodoRead])
def list_user_todos(
    user_id: int,
    db: Session = Depends(get_db),
):
    todos = get_user_todos(db, user_id)
    if todos is None:
        raise HTTPException(status_code=404, detail="User not found")
    return todos
