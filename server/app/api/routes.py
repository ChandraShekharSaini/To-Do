from fastapi import APIRouter

from app.modules.addtodos.router import router as add_todos_router
from app.modules.addtodos.router import todos_router
from app.modules.deletetodos.router import router as delete_todos_router
from app.modules.users.router import router as users_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(add_todos_router)
api_router.include_router(delete_todos_router)
api_router.include_router(todos_router)
api_router.include_router(users_router)
