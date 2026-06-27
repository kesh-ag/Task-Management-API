import logging
from fastapi import HTTPException
from sqlmodel import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from .repository import create_task, update_task, delete_task, list_tasks, get_task_by_id,get_user_by_id
from .models import TaskRecord, UserRecord  
from .schemas import TaskCreate, TaskUpdate 
logger = logging.getLogger(__name__)

async def create_task_service(task_create: TaskCreate, session: AsyncSession):
    if task_create.status not in ["Pending", "In progress", "Completed"]:
        raise HTTPException(status_code=400, detail="Invalid status value")
    if task_create.assigned_to:
        user_check = await get_user_by_id(task_create.assigned_to, session)
        if not user_check:
            raise HTTPException(status_code=404, detail="Employee ID not found")
    task = TaskRecord(title=task_create.title, description=task_create.description, status=task_create.status, assigned_to=task_create.assigned_to)
    try:
        return await create_task(task, session)
    except IntegrityError as e:
        logger.error(f"Integrity error (task_id=None, user_id={task_create.assigned_to}): {e}")
        raise HTTPException(status_code=400, detail="Task creation failed due to integrity error")
    
async def update_task_service(task_id: int, task_update: TaskUpdate, session: AsyncSession):
    task = await get_task_by_id(task_id, session)
    if not task:
        raise HTTPException(status_code=404, detail="Task ID not found")
    if task_update.status and task_update.status not in ["Pending", "In progress", "Completed"]:
        raise HTTPException(status_code=400, detail="Invalid status value")
    if task_update.assigned_to:
        user_check = await get_user_by_id(task_update.assigned_to, session)
        if not user_check:
            raise HTTPException(status_code=404, detail="Employee ID not found")
    updated_task=task_update.model_dump(exclude_unset=True)
    task.sqlmodel_update(updated_task)
    try:
        return await update_task(task_id, task, session)
    except IntegrityError as e:
        logger.error(f"Integrity error updating task: {e}")
        raise HTTPException(status_code=400, detail="Task update failed due to integrity error")
    
async def delete_task_service(task_id: int, session: AsyncSession):
    task = await get_task_by_id(task_id, session)
    if not task:
        raise HTTPException(status_code=404, detail="Task ID not found")
    if task.status == "Completed":
        raise HTTPException(status_code=400, detail="Cannot delete a task that has been completed")
    try:
        return await delete_task(task, session)
    except Exception as e:
        logger.error(f"Error deleting task with ID {task_id}: {e}")
        raise HTTPException(status_code=500, detail="Task deletion failed")
    
async def list_tasks_service(session: AsyncSession):
    try:
        return await list_tasks(session)
    except Exception as e:
        logger.error(f"Error listing tasks: {e}")
        raise HTTPException(status_code=500, detail="Task listing failed")
    
async def get_task_by_id_service(task_id: int, session: AsyncSession):
    task = await get_task_by_id(task_id, session)   
    if not task:
             raise HTTPException(status_code=404, detail="Task ID not found")
    return task
 

