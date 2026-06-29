from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession
import logging
from .models import TaskRecord, UserRecord

logger = logging.getLogger(__name__)

async def create_task(task:TaskRecord,session:AsyncSession):
    try:
        session.add(task)
        await session.commit()
        await session.refresh(task)
        logger.info(f"Created task with ID {task.id}: {task}")
        return task
    except Exception as e:
        logger.error(f"Error creating task: {e}")
        await session.rollback()
        raise
    

async def update_task(task_id: int, task:TaskRecord,session:AsyncSession):
    try: 
        session.add(task)
        await session.commit()
        await session.refresh(task)
        logger.info(f"Updated task with ID {task_id}: {task}")
        return task
    except Exception as e:
        logger.error(f"Error updating task: {e}")
        await session.rollback()
        logger.exception("Task update failed")
        raise

async def delete_task(task:TaskRecord,session:AsyncSession):
    try:
        await session.delete(task)
        await session.commit()
        logger.info(f"Deleted task with ID {task.id}")
        return "Task Deleted"
    except Exception as e:
        logger.error(f"Error deleting task: {e}")
        await session.rollback()
        logger.exception("Task deletion failed")
        raise

async def list_tasks(session:AsyncSession):
    try:
        statement=select(TaskRecord)
        result= await session.execute(statement)
        return result.scalars().all()
    except Exception as e:
        logger.error(f"Error listing tasks: {e}")
        logger.exception("Task listing failed")
        raise

async def get_task_by_id(task_id:int,session:AsyncSession):
    try:
        statement=select(TaskRecord).where(TaskRecord.id==task_id)
        task= await session.execute(statement)
        logger.info(f"Fetched task with ID {task_id}: {task}")
        return task.scalar_one_or_none()
    except Exception as e:
        logger.error(f"Error fetching task: {e}")
        logger.exception("Task fetching failed")
        raise

async def get_user_by_id(user_id:int,session:AsyncSession):
    try:
        statement=select(UserRecord).where(UserRecord.user_id==user_id)
        user= await session.execute(statement)
        logger.info(f"Fetched user with ID {user_id}: {user}")
        return user.scalar_one_or_none()
    except Exception as e:
        logger.error(f"Error fetching user: {e}")
        logger.exception("User fetching failed")
        raise

async def list_users(session:AsyncSession):
    try:
        statement=select(UserRecord)
        result= await session.execute(statement)
        return result.scalars().all()
    except Exception as e:
        logger.error(f"Error listing users: {e}")
        logger.exception("User listing failed")
        raise

async def create_user(user:UserRecord,session:AsyncSession):
    try:
        session.add(user)
        await session.commit()
        await session.refresh(user)
        logger.info(f"Created user with ID {user.user_id}: {user}")
        return user
    except Exception as e:
        logger.error(f"Error creating user: {e}")
        await session.rollback()
        logger.exception("User creation failed")
        raise