from fastapi import APIRouter
from pydantic import BaseModel

from fixtures import TASKS_JSON as fixtures_tasks

router = APIRouter(prefix="/tasks", tags=["tasks"])


class TaskCreate(BaseModel):
    title: str

class Task(BaseModel):
    name: str
    pomodoro_count: int



tasks = []

@router.get("/")
async def get_tasks():
    return {
        "data": fixtures_tasks
    }

@router.post("/")
async def create_task(task: TaskCreate):
    task_data = {
        "id": len(tasks) + 1,
        "title": task.title,
    }

    tasks.append(task_data)

    return task_data

@router.put("/{task_id}")
async def update_task(task_id: int, task: TaskCreate):
    if task_id < 0 or task_id >= len(tasks):
        return {"error": "Task not found"}

    tasks[task_id] = task.title

    return {
        "message": "Task updated",
        "task": task.title,
    }

