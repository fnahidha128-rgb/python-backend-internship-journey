from fastapi import FastAPI, HTTPException

from schemas import Task

from database import (
    init_db,
    db_get_all_tasks,
    db_get_task,
    db_create_task,
    db_update_task,
    db_delete_task
)

app = FastAPI()


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def home():
    return {
        "message": "Task API is running"
    }


@app.get("/tasks")
def get_tasks():
    return db_get_all_tasks()


@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    task = db_get_task(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@app.post("/tasks")
def create_task(task: Task):
    return db_create_task(task.title)


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):

    existing_task = db_get_task(task_id)

    if existing_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return db_update_task(
        task_id,
        task.title,
        existing_task["completed"]
    )


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    success = db_delete_task(task_id)

    if not success:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully"
    }