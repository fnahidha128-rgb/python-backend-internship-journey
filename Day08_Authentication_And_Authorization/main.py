from fastapi import FastAPI

from database import init_db

from routers.auth import router as auth_router
from routers.tasks import router as tasks_router

app = FastAPI()


@app.on_event("startup")
def startup():

    init_db()


app.include_router(auth_router)
app.include_router(tasks_router)