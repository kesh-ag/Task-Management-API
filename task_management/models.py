from enum import Enum
from pydantic import EmailStr
from sqlalchemy import Column,DateTime,func
from datetime import datetime
from sqlmodel import Field, SQLModel,Relationship
from typing import Optional


class TaskStatus(str,Enum):
    pending = "Pending"
    in_progress = "In progress"
    completed = "Completed"

class UserRole(str,Enum):
    admin="Admin"
    employee="Employee"

class UserRecord(SQLModel,table=True):
    __tablename__="Users"
    user_id: int | None=Field(default=None,primary_key=True)
    user_email:EmailStr=Field(unique=True,index=True)
    user_name: str|None=Field(default="Anonymous")
    role: UserRole|None=Field(default=UserRole.employee)
    tasks: list["TaskRecord"] = Relationship(back_populates="employee",sa_relationship_kwargs={"cascade":"all,delete-orphan"})


class TaskRecord(SQLModel,table=True):
    __tablename__="Tasks"
    id: int|None= Field(default=None,primary_key=True)
    title: str=Field(index=True)
    description: str | None=Field(default="Blank")
    status: TaskStatus=Field(index=True)
    assigned_to: int|None=Field(foreign_key="Users.user_id")
    created_at:datetime=Field(sa_column=Column(DateTime(timezone=True),server_default=func.now()))
    employee: Optional["UserRecord"] = Relationship(back_populates="tasks")