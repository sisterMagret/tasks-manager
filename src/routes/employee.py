from typing import List

from fastapi import APIRouter, status, HTTPException

from src.schemas import EmployeeCreate, EmployeeResponse, TaskResponse
from src.services import EmployeeService, TaskService

router = APIRouter(prefix="/employees", tags=["employees"])


@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_employee(employee_data: EmployeeCreate):
    """Register a new employee.
    
    Input (JSON):
    {
      "name": "Alice"
    }
    
    Returns: The created employee object with an auto-generated id.
    """
    if not employee_data.name or not employee_data.name.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Employee name cannot be empty"
        )
    
    employee = EmployeeService.create_employee(name=employee_data.name)
    return employee


@router.get("/", response_model=List[EmployeeResponse])
def get_employees():
    """Get all employees.
    
    Returns: List of all employees.
    """
    employees = EmployeeService.get_employees()
    return employees


@router.get(
    "/{employee_id}/tasks",
    response_model=List[TaskResponse],
)
def get_employee_tasks(employee_id: int):
    """List all tasks assigned to an employee.
    
    Args:
        employee_id: ID of the employee.
    
    Returns: A list of all tasks assigned to that employee.
    """
    employee = EmployeeService.get_employee(employee_id)
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    tasks = TaskService.get_tasks_for_employee(employee_id)
    return tasks



