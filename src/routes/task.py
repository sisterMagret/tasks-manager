from typing import List

from fastapi import APIRouter, status, HTTPException

from src.schemas import (
    AssignTaskRequest,
    AssignTaskResponse,
    TaskCreate,
    TaskResponse,
)
from src.services import TaskService, EmployeeService


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_task(task_data: TaskCreate):
    """Create a new task.
    
    Input (JSON):
    {
      "title": "Fix login bug",
      "priority": "high"
    }
    
    Returns: The created task object with an auto-generated id.
    """
    if not task_data.title or not task_data.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Task title cannot be empty"
        )
    
    if not task_data.priority or not task_data.priority.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Task priority cannot be empty"
        )
    
    task = TaskService.create_task(
        title=task_data.title,
        priority=task_data.priority
    )
    return task


@router.post(
    "/assign",
    response_model=AssignTaskResponse,
    status_code=status.HTTP_200_OK,
)
def assign_task(assign_data: AssignTaskRequest):
    """Assign a task to an employee.
    
    Rules:
    - A task can only be assigned to one employee at a time.
    - An employee cannot have more than 3 active tasks.
    
    Input (JSON):
    {
      "employeeId": 1,
      "taskId": 2
    }
    
    Returns:
    {
      "message": "Task assigned successfully"
    }
    """
    try:
        TaskService.assign_task(
            task_id=assign_data.task_id,
            employee_id=assign_data.employee_id
        )
        return {"message": "Task assigned successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/", response_model=List[TaskResponse])
def get_tasks():
    """Get all tasks.
    
    Returns: List of all tasks.
    """
    tasks = TaskService.get_tasks()
    return tasks


@router.post(
    "/{task_id}/complete",
    status_code=status.HTTP_200_OK,
)
def complete_task(task_id: int):
    """Mark a task as completed.
    
    Returns: Confirmation message.
    """
    try:
        TaskService.complete_task(task_id)
        return {"message": "Task completed successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.post(
    "/{task_id}/unassign",
    status_code=status.HTTP_200_OK,
)
def unassign_task(task_id: int):
    """Unassign a task from an employee.
    
    Returns: Confirmation message.
    """
    try:
        TaskService.unassign_task(task_id)
        return {"message": "Task unassigned successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

