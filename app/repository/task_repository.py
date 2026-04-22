from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.task_model import Task

class TaskRepository:

    @staticmethod
    async def create_task(db: AsyncSession, title: str, description: str):
        new_task = Task(title=title, description=description)
        db.add(new_task)
        await db.commit()
        await db.refresh(new_task)
        return new_task

    @staticmethod
    async def get_tasks(db: AsyncSession):
        result = await db.execute(select(Task))
        return result.scalars().all()