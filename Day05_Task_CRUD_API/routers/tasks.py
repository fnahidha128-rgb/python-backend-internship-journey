from fastapi import APIRouter, HTTPException
from schemas import TaskCreate, TaskUpdate
router = APIRouter()
tasks = []

class Task(BaseModel):
    id: int
    title: str 

@router.post("/tasks")
def add_task(task:Task):
    tasks.append(task)
    return {"message":"Added","task":task}

@router.delete("/tasks/{id}")
def delete_tasks(id: int):
    for task in tasks:
        if task.id == id:
            tasks.remove(task)
    return {"Message":"Deleted"}

@router.get("/tasks")
def get_tasks():
    return tasks