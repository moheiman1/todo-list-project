from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional
from enum import Enum

class PriorityEnum(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, example="Buy groceries")
    description: Optional[str] = Field(None, max_length=1000, example="Milk, Eggs, Bread")
    due_date: Optional[datetime] = Field(None, example="2024-12-31T23:59:59")
    priority: PriorityEnum = Field(default=PriorityEnum.MEDIUM, example="medium")
    category: Optional[str] = Field(None, max_length=50, example="personal")

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    is_completed: Optional[bool] = None
    due_date: Optional[datetime] = None
    priority: Optional[PriorityEnum] = None
    category: Optional[str] = Field(None, max_length=50)

class TaskInDB(TaskBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    is_completed: bool = False
    created_at: datetime
    updated_at: Optional[datetime] = None

class TaskResponse(TaskInDB):
    pass