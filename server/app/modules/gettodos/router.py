from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from server.app.core.database import get_db

router = APIRouter(prefix="/gettodos", tags=["todos"])


def get_todos(db: Session = Depends(get_db)):
    # Placeholder implementation for fetching todos
    pass
    