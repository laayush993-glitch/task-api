# Personal Task Manager API

A RESTful task management backend built with **FastAPI**, **Pydantic**, and **SQLite**.

## Features
- **REST Endpoints:** Full CRUD support (GET /tasks, POST /tasks, PUT /tasks/{id}/complete, DELETE /tasks/{id}).
- **Data Validation:** Request and response validation powered by Pydantic schemas.
- **Persistent Storage:** Lightweight SQLite database (	asks.db) with parameterized queries.
- **Interactive Docs:** Built-in Swagger UI at /docs.

## Quick Start
`ash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn main:app --reload
`
Open http://127.0.0 in your browser to test the API.
