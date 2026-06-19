from fastapi import APIRouter, Depends

from dependencies import get_current_user

router = APIRouter()


@router.get("/tasks")
def get_tasks(
    current_user=Depends(get_current_user)
):

    return {
        "message": f"Welcome {current_user}",
        "tasks": [
            "Learn FastAPI",
            "Complete Day 8"
        ]
    }