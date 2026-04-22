from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.task_schema import TaskCreate
from app.repository.task_repository import TaskRepository

router = APIRouter()

@router.post("/tasks")
async def create_task(task: TaskCreate, db: AsyncSession = Depends(get_db)):
    return await TaskRepository.create_task(db, task.title, task.description)

@router.get("/tasks")
async def get_tasks(db: AsyncSession = Depends(get_db)):
    return await TaskRepository.get_tasks(db)