from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import List

app = FastAPI()

next_id = 1

class TaskCreate(BaseModel):
    title: str
    description: str
    
    
class Task(TaskCreate):
    id: int
    created_at: datetime
    updated_at: datetime
    is_completed: bool

class Database:
    def __init__(self):
        self._task:List[Task] = []
        
    def create_task(self, task: Task):
        self._task.append(task)
        
    def get_tasks(self):
        return self._task
    
task_instance = Database()

def generate_next_id():
    global next_id
    next_id += 1

    
#endpoints

@app.get("/")
def index():
    return{
        "message": "Todo App"
    }
    
@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    if not task.title or not task.description:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        )
    global next_id
    new_task = Task(
        title=task.title,
        description=task.description,
        next_id=id,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        is_completed=False
    )
    generate_next_id()
    task_instance.create_task(task= new_task)
    
    return{
        "success": True,
        "data": new_task,
        "message": "Task created Succesfully"
    }
    
@app.get("/tasks")
def get_all_task():
    task = task_instance.get_tasks()
    return{
        "data": task
    }