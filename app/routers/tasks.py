from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.services import task_service


router = APIRouter()


class TaskListResponse(BaseModel):
    tasks: list[TaskResponse]


class TaskMutationResponse(BaseModel):
    message: str
    task: TaskResponse


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post(
    "/tasks",
    response_model=TaskMutationResponse,
)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    created_task = task_service.create_task(
        db,
        task.title,
        task.description,
    )

    return {
        "message": "Task created successfully",
        "task": created_task,
    }


@router.get(
    "/tasks",
    response_model=TaskListResponse,
)
def get_tasks(db: Session = Depends(get_db)):
    return {
        "tasks": task_service.get_tasks(db)
    }


@router.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = task_service.get_task(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return task


@router.put(
    "/tasks/{task_id}",
    response_model=TaskMutationResponse,
)
def update_task(
    task_id: int,
    updated_task: TaskUpdate,
    db: Session = Depends(get_db),
):
    task = task_service.update_task(
        db,
        task_id,
        updated_task.title,
        updated_task.description,
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return {
        "message": "Task updated successfully",
        "task": task,
    }


@router.delete(
    "/tasks/{task_id}",
    response_model=TaskMutationResponse,
)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = task_service.delete_task(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return {
        "message": "Task deleted successfully",
        "task": task,
    }
@router.get("/search")
def search_tasks(keyword: str, db: Session = Depends(get_db)):
    return {
        "keyword": keyword,
        "tasks": task_service.search_tasks(db, keyword),
    }