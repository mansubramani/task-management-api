from fastapi import FastAPI

from app.database import Base, engine
from app.models.task import Task
from app.routers.tasks import router as task_router


Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Task Management API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(task_router)