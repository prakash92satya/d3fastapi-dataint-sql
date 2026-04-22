from fastapi import FastAPI
from app.api.task import router as task_router
from app.core.database import engine, Base

app = FastAPI()

app.include_router(task_router)

# Create tables (dev only)
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)



@app.get("/")
def root():
    return {"message": "Day 3 Working  sqllite3 data init.."}

