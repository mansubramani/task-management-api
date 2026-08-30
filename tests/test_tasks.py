import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base
from app.models.task import Task as TaskModel
from app.routers.tasks import get_db
from tests.test_database import engine, TestingSessionLocal


def override_get_db():
    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = TestingSessionLocal()

    initial_task = TaskModel(
        title="Learn Python",
        description="Practice Python basics",
    )

    db.add(initial_task)
    db.commit()

    db.close()


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_create_task():
    response = client.post(
        "/tasks",
        json={
            "title": "Learn Python",
            "description": "Practice Python basics",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Task created successfully"
    assert data["task"]["title"] == "Learn Python"
    assert data["task"]["description"] == "Practice Python basics"

def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200

    data = response.json()

    assert "tasks" in data
    assert len(data["tasks"]) > 0

def test_get_task():
    response = client.get("/tasks/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Learn Python"

def test_update_task():
    response = client.put(
        "/tasks/1",
        json={
            "title": "Learn FastAPI",
            "description": "Build REST APIs with FastAPI",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Task updated successfully"
    assert data["task"]["id"] == 1
    assert data["task"]["title"] == "Learn FastAPI"
    assert data["task"]["description"] == "Build REST APIs with FastAPI"

def test_delete_task():
    response = client.delete("/tasks/1")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Task deleted successfully"

def test_get_task_not_found():
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_update_task_not_found():
    response = client.put(
        "/tasks/999",
        json={
            "title": "Test",
            "description": "Test description",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_delete_task_not_found():
    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_create_task_missing_title():
    response = client.post(
        "/tasks",
        json={
            "description": "Task without title",
        },
    )

    assert response.status_code == 422

def test_update_task_missing_title():
    response = client.put(
        "/tasks/1",
        json={
            "description": "Updated description only",
        },
    )

    assert response.status_code == 422

def test_create_task_empty_title():
    response = client.post(
        "/tasks",
        json={
            "title": "",
            "description": "Task with empty title",
        },
    )

    assert response.status_code == 422

def test_create_task_missing_description():
    response = client.post(
        "/tasks",
        json={
            "title": "Task without description",
        },
    )

    assert response.status_code == 422

def test_create_task_wrong_data_type():
    response = client.post(
        "/tasks",
        json={
            "title": 12345,
            "description": "Testing wrong data type",
        },
    )

    assert response.status_code == 422
def test_complete_crud_flow():
    # CREATE
    create_response = client.post(
        "/tasks",
        json={
            "title": "CRUD Test",
            "description": "Testing complete CRUD flow",
        },
    )

    assert create_response.status_code == 200

    created_task = create_response.json()["task"]
    task_id = created_task["id"]

    # READ
    get_response = client.get(f"/tasks/{task_id}")

    assert get_response.status_code == 200
    assert get_response.json()["id"] == task_id

    # UPDATE
    update_response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "CRUD Test Updated",
            "description": "Updated CRUD test",
        },
    )

    assert update_response.status_code == 200
    assert update_response.json()["task"]["title"] == "CRUD Test Updated"

    # DELETE
    delete_response = client.delete(f"/tasks/{task_id}")

    assert delete_response.status_code == 200

    # VERIFY DELETED
    get_deleted_response = client.get(f"/tasks/{task_id}")

    assert get_deleted_response.status_code == 404

def test_search_task():
    response = client.get("/search?keyword=python")

    assert response.status_code == 200

    data = response.json()

    assert data["keyword"] == "python"
    assert len(data["tasks"]) > 0
    assert data["tasks"][0]["title"] == "Learn Python"


def test_search_task_not_found():
    response = client.get("/search?keyword=xyz123")

    assert response.status_code == 200

    data = response.json()

    assert data["keyword"] == "xyz123"
    assert data["tasks"] == []


def test_search_task_case_insensitive():
    response = client.get("/search?keyword=PYTHON")

    assert response.status_code == 200

    data = response.json()

    assert len(data["tasks"]) > 0
    assert data["tasks"][0]["title"] == "Learn Python"