from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
import database
from schemas import TaskCreate, TaskResponse

app = FastAPI(title="Personal Task Manager API")

@app.on_event("startup")
def startup():
    database.init_db()

@app.get("/")
def serve_frontend():
    return FileResponse("index.html")

@app.get("/health")
def health_check():
    tasks = database.get_all_tasks()
    return {"status": "ok", "database": "neon-postgresql", "total-tasks": len(tasks)}
def serve_frontend():
    return FileResponse("index.html")

@app.get("/tasks", response_model=list[TaskResponse])
def read_tasks():
    return database.get_all_tasks()

@app.post("/tasks", response_model=TaskResponse, status_code=201)
def add_task(task: TaskCreate):
    return database.create_task(task.title, task.priority)

@app.put("/tasks/{task_id}/complete", response_model=TaskResponse)
def complete_task(task_id: int):
    updated = database.mark_task_completed(task_id)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):
    deleted = database.delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": f"Task #{task_id} deleted"}
