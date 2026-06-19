from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: str
    status: str


class TaskResponse(BaseModel):
    id: int
    title: str
    status: str