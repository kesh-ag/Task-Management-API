from fastapi import FastAPI
from task_management.routes import router as task_router
from core.database import engine 
from task_management.models import Base

print("Starting the FastAPI application...")
app = FastAPI(
title="Simple Task Management API",
version="0.1.0"
)

@app.on_event("startup") 
async def on_startup(): 
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(task_router)
@app.get("/health")
async def health():
    return {"status": "ok"}