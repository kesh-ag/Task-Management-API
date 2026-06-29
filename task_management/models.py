from enum import Enum
from sqlalchemy import DateTime, ForeignKey, Integer, String, Enum as SQLEnum, func
from sqlalchemy.orm import declarative_base, relationship, Mapped, mapped_column
from datetime import datetime
from typing import Optional, List

Base = declarative_base()


class TaskStatus(str, Enum):
    pending = "Pending"
    in_progress = "In progress"
    completed = "Completed"


class UserRole(str, Enum):
    admin = "Admin"
    member = "Member"


class UserRecord(Base):
    __tablename__ = "Users"
    
    user_id: Mapped[int] = mapped_column(primary_key=True)
    user_email: Mapped[str] = mapped_column(String, unique=True, index=True)
    user_name: Mapped[str] = mapped_column(String, default="Anonymous")
    role: Mapped[UserRole] = mapped_column(SQLEnum(UserRole), default=UserRole.member)
    
    tasks: Mapped[List["TaskRecord"]] = relationship("TaskRecord", back_populates="employee", cascade="all, delete-orphan")


class TaskRecord(Base):
    __tablename__ = "Tasks"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str] = mapped_column(String, default="Blank")
    status: Mapped[TaskStatus] = mapped_column(SQLEnum(TaskStatus), index=True)
    assigned_to: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("Users.user_id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    
    employee: Mapped[Optional["UserRecord"]] = relationship("UserRecord", back_populates="tasks")