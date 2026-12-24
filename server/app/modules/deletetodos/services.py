from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.modules.addtodos.models import Todo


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
