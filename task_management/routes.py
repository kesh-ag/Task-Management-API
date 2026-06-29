from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .service import create_task_service, update_task_service, delete_task_service, list_tasks_service,get_task_by_id_service,create_user_service,list_users_service
from .schemas import TaskResponse,TaskCreateRequest, TaskUpdateRequest,UserCreateRequest,UserResponse
from core.database import get_session

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/",response_model=TaskResponse, status_code=201)
async def create_task_route(task_create: TaskCreateRequest, session: AsyncSession = Depends(get_session)):
    return await create_task_service(task_create, session)

@router.get("/",response_model=list[TaskResponse])
async def list_tasks_route(session: AsyncSession = Depends(get_session)):
    return await list_tasks_service(session)

@router.post("/createusers",response_model=UserResponse)
async def create_user_route(user_create: UserCreateRequest, session: AsyncSession = Depends(get_session)):
    return await create_user_service(user_create, session)

@router.get("/listusers",response_model=list[UserResponse])
async def list_users_route(session: AsyncSession = Depends(get_session)):
    return await list_users_service(session)

@router.get("/{id}",response_model=TaskResponse)
async def get_task_route(id: int, session: AsyncSession = Depends(get_session)):
    return await get_task_by_id_service(id, session)

@router.put("/{id}",response_model=TaskResponse)
async def update_task_route(id: int, task_update: TaskUpdateRequest, session: AsyncSession = Depends(get_session)):
    return await update_task_service(id, task_update, session)

@router.delete("/{id}")
async def delete_task_route(id: int, session: AsyncSession = Depends(get_session)):
    return await delete_task_service(id, session)

