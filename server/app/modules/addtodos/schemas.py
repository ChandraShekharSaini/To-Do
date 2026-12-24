from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TodoCreate(BaseModel):
    user_id: int | None = Field(default=None, gt=0)
    todo: str = Field(min_length=1, max_length=255)

    @field_validator("todo")
    @classmethod
    def strip_todo(cls, value: str) -> str:
        todo = value.strip()
        if not todo:
            raise ValueError("To-do cannot be blank")
        return todo


class TodoRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    todo: str
    user_id: int | None
    completed: bool
    created_at: datetime
    updated_at: datetime
