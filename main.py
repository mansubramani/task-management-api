from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Task(BaseModel):
    title: str
    description: str


tasks = []


@app.get("/")
def home():
    return {"message": "Task Management API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/tasks")
def create_task(task: Task):
    task_data = {
        "id": len(tasks) + 1,
        "title": task.title,
        "description": task.description,
    }

    tasks.append(task_data)

    return {
        "message": "Task created successfully",
        "task": task_data,
    }


@app.get("/tasks")
def get_tasks():
    return {
        "tasks": tasks
    }


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found",
    )


@app.get("/search")
def search_tasks(keyword: str):
    return {
        "keyword": keyword,
        "message": "Searching tasks",
    }
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["description"] = updated_task.description

            return {
                "message": "Task updated successfully",
                "task": task,
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found",
    )
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)

            return {
                "message": "Task deleted successfully",
                "task": task,
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found",
    )