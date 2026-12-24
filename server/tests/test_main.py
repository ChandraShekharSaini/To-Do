import pytest
from fastapi.testclient import TestClient
from datetime import datetime
from unittest.mock import MagicMock

from app.core.database import get_db
from app.main import app
from app.modules.addtodos.models import Todo
from app.modules.users.models import User


client = TestClient(app)


@pytest.fixture
def db_session():
    session = MagicMock()

    def refresh_todo(todo):
        todo.id = 1
        todo.created_at = datetime(2026, 1, 1, 12, 0)
        todo.updated_at = datetime(2026, 1, 1, 12, 0)
        if isinstance(todo, Todo):
            todo.completed = False

    session.refresh.side_effect = refresh_todo
    session.get.return_value = object()

    def override_get_db():
        yield session

    app.dependency_overrides[get_db] = override_get_db
    yield session
    app.dependency_overrides.pop(get_db, None)


def test_save_todo_endpoint_saves_todo(db_session):
    response = client.post(
        "/api/v1/save",
        json={"user_id": 1, "todo": "  Buy milk  "},
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "todo": "Buy milk",
        "user_id": 1,
        "completed": False,
        "created_at": "2026-01-01T12:00:00",
        "updated_at": "2026-01-01T12:00:00",
    }
    saved_todo = db_session.add.call_args.args[0]
    assert saved_todo.todo == "Buy milk"
    assert saved_todo.user_id == 1
    db_session.get.assert_called_once_with(User, 1)
    db_session.commit.assert_called_once()


def test_save_todo_endpoint_rejects_blank_value(db_session):
    response = client.post(
        "/api/v1/save",
        json={"user_id": 1, "todo": "   "},
    )

    assert response.status_code == 422
    db_session.add.assert_not_called()


def test_save_todo_endpoint_rejects_unknown_user(db_session):
    db_session.get.return_value = None

    response = client.post(
        "/api/v1/save",
        json={"user_id": 999, "todo": "Buy milk"},
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user_returns_generated_id(db_session):
    response = client.post(
        "/api/v1/users",
        json={"username": "alex", "email": "alex@example.com"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "username": "alex",
        "email": "alex@example.com",
        "created_at": "2026-01-01T12:00:00",
        "updated_at": "2026-01-01T12:00:00",
    }
