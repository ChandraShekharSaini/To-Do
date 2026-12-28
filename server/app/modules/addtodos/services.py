from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.modules.addtodos.models import Todo
from app.modules.addtodos.schemas import TodoCreate
from app.modules.users.models import User


def save_todo(db: Session, payload: TodoCreate) -> Todo | None:
    if payload.user_id is not None and db.get(User, payload.user_id) is None:
        return None

    todo = Todo(todo=payload.todo, user_id=payload.user_id)
    try:
        db.add(todo)
        db.commit()
        db.refresh(todo)
    except SQLAlchemyError:
        db.rollback()
        raise
    return todo


def get_user_todos(db: Session, user_id: int) -> list[Todo] | None:
    if db.get(User, user_id) is None:
        return None

    statement = (
        select(Todo)
        .where(Todo.user_id == user_id)
        .order_by(Todo.id)
    )
    return list(db.scalars(statement).all())


def delete_todo(db: Session, todo_id: int) -> bool:
    todo = db.get(Todo, todo_id)
    if todo is None:
        return False

    try:
        db.delete(todo)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
    return True