from fastapi import APIRouter, HTTPException

from schemas import TaskCreate, TaskUpdate

from database import (
    db_get_all_tasks,
    db_get_tasks_by_status,
    db_get_task,
    db_create_task,
    db_update_task,
    db_delete_task
)

router = APIRouter()


# GET ALL TASKS + SEARCH
@router.get("/tasks")
def get_tasks(status: str = None):

    if status:

        return db_get_tasks_by_status(status)

    return db_get_all_tasks()


# GET ONE TASK
@router.get("/tasks/{task_id}")
def get_task(task_id: int):

    task = db_get_task(task_id)

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# CREATE TASK
@router.post("/tasks")
def create_task(task: TaskCreate):

    return db_create_task(task)


# UPDATE TASK
@router.put("/tasks/{task_id}")
def update_task(
        task_id: int,
        task: TaskUpdate
):

    updated_task = db_update_task(
        task_id,
        task
    )

    if not updated_task:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return updated_task


# DELETE TASK
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    deleted = db_delete_task(task_id)

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully"
    }