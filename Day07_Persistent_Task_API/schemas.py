from pydantic import BaseModel


class Task(BaseModel):
    title: str


class TaskResponse(BaseModel):
    id: int
    title: str
    completed: bool