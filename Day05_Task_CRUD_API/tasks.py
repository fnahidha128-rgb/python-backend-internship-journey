from fastapi import APIRouter, HTTPException
from schemas import TaskCreate, TaskUpdate

router = APIRouter()

tasks = {}
current_id = 1


# GET all tasks
@router.get("/tasks")
def get_all_tasks():

    return list(tasks.values())


# GET one task
@router.get("/tasks/{task_id}")
def get_task(task_id: int):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return tasks[task_id]


# POST create task
@router.post("/tasks")
def create_task(task: TaskCreate):

    global current_id

    new_task = {
        "id": current_id,
        "title": task.title,
        "completed": False
    }

    tasks[current_id] = new_task

    current_id += 1

    return new_task


# PUT update task
@router.put("/tasks/{task_id}")
def update_task(
        task_id: int,
        task: TaskUpdate
):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    tasks[task_id]["title"] = task.title
    tasks[task_id]["completed"] = task.completed

    return tasks[task_id]


# DELETE task
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    del tasks[task_id]

    return {
        "message": "Task deleted successfully"
    }


# BONUS
@router.patch("/tasks/{task_id}/complete")
def complete_task(task_id: int):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    tasks[task_id]["completed"] = True

    return tasks[task_id]