from pydantic import BaseModel, Field
from typing import Optional


class TaskCreate(BaseModel):
    """Schema for creating a new task."""

    title: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        description="Title of the task (1-10000 characters).",
    )
    priority: str = Field(
        ...,
        description="Priority of the task (e.g., 'high', 'medium', 'low')."
    )


class TaskResponse(BaseModel):
    """Schema for task response."""

    id: int = Field(
        ..., description="Unique identifier of the task."
    )
    title: str = Field(
        ..., description="Title of the task."
    )
    priority: str = Field(
        ..., description="Priority of the task."
    )
    assigned_to: Optional[int] = Field(
        None, description="ID of the employee assigned to this task."
    )
    status: str = Field(
        default="pending", description="Status of the task (pending, completed)."
    )


class EmployeeCreate(BaseModel):
    """Schema for creating a new employee."""

    name: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Name of the employee (1-255 characters).",
    )
    
class EmployeeResponse(BaseModel):
    """Schema for employee response."""

    id: int = Field(
        ..., description="Unique identifier of the employee."
    )
    name: str = Field(
        ..., description="Name of the employee."
    )
    
class AssignTaskRequest(BaseModel):
    """Schema for assigning a task to an employee."""

    task_id: int = Field(
        ...,
        description="ID of the task to be assigned."
    )
    employee_id: int = Field(
        ...,
        description="ID of the employee to whom the task will be assigned."
    )


class AssignTaskResponse(BaseModel):
    """Schema for task assignment response."""
    
    message: str = Field(
        ...,
        description="Confirmation message."
    )