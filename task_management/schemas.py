from pydantic import BaseModel,EmailStr,ConfigDict
from datetime import datetime
from .models import TaskStatus

class TaskCreateRequest(BaseModel):
    title: str
    description: str="Blank"
    status: TaskStatus=TaskStatus.pending
    assigned_to: int| None=None #user_id of the employee to whom the task is assigned

class TaskUpdateRequest(BaseModel):
    title: str | None=None
    description: str | None=None
    status: TaskStatus|None=None
    assigned_to: int | None=None #user_id of the employee to whom the task is assigned

class TaskResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: int
    title: str
    description: str
    status: TaskStatus=TaskStatus.pending
    assigned_to: int | None=None #user_id of the employee to whom the task is assigned
    created_at: datetime