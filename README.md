# Task Management API

A simple Task Management REST API built with FastAPI, SQLAlchemy, and SQLite.

## Features

- Create tasks
- Get all tasks
- Get a task by ID
- Update tasks
- Delete tasks
- Search tasks by keyword
- Request validation with Pydantic
- SQLite database persistence
- Automated testing with Pytest

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get one task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |
| GET | `/search?keyword=python` | Search tasks |

## Run the Project

Activate the virtual environment:

```powershell
venv\Scripts\activate