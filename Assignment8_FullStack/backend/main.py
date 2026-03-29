from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from tinydb import TinyDB, Query
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="Task Management API")

# Setup CORS to allow React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Since it's a simple assignment, allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize TinyDB
db_path = os.path.join(os.path.dirname(__file__), "database.json")
db = TinyDB(db_path)
tasks_table = db.table("tasks")

# Pydantic models for request and response validation
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "Pending"

class Task(TaskCreate):
    id: int

@app.get("/")
def read_root():
    return {"message": "Welcome to the Task Management API. Go to /docs for API documentation."}

@app.post("/api/tasks", response_model=Task)
def create_task(task: TaskCreate):
    # Insert new task into TinyDB and get its document ID
    task_id = tasks_table.insert(task.model_dump())
    return {**task.model_dump(), "id": task_id}

@app.get("/api/tasks", response_model=List[Task])
def get_tasks():
    # Retrieve all tasks and add the document ID
    tasks = []
    for item in tasks_table.all():
        tasks.append({**item, "id": item.doc_id})
    return tasks

@app.put("/api/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: TaskCreate):
    if tasks_table.contains(doc_id=task_id):
        tasks_table.update(updated_task.model_dump(), doc_ids=[task_id])
        return {**updated_task.model_dump(), "id": task_id}
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: int):
    if tasks_table.contains(doc_id=task_id):
        tasks_table.remove(doc_ids=[task_id])
        return {"message": "Task deleted successfully"}
    raise HTTPException(status_code=404, detail="Task not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
