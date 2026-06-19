"""In-memory storage and business logic for task assignment API."""

from typing import Dict, List, Optional


class InMemoryStore:
    """Simple in-memory storage for tasks and employees."""
    
    def __init__(self):
        self.tasks: Dict[int, dict] = {}  # task_id -> task data
        self.employees: Dict[int, dict] = {}  # employee_id -> employee data
        self.task_counter = 0
        self.employee_counter = 0


# Global in-memory store instance
store = InMemoryStore()


class TaskService:
    """Service handling task-related operations."""

    @staticmethod
    def create_task(title: str, priority: str) -> dict:
        """Create a new task.

        Args:
            title: Title of the task.
            priority: Priority of the task.

        Returns:
            dict: The created task with auto-generated id.
        """
        store.task_counter += 1
        task = {
            "id": store.task_counter,
            "title": title,
            "priority": priority,
            "assigned_to": None,
            "status": "pending"
        }
        store.tasks[store.task_counter] = task
        return task
    
    @staticmethod
    def get_tasks() -> List[dict]:
        """Get all tasks.

        Returns:
            List[dict]: List of all tasks.
        """
        return list(store.tasks.values())
    
    @staticmethod
    def get_task(task_id: int) -> Optional[dict]:
        """Get a task by ID.

        Args:
            task_id: ID of the task to retrieve.

        Returns:
            dict: The task if found, None otherwise.
        """
        return store.tasks.get(task_id)
    
    @staticmethod
    def assign_task(task_id: int, employee_id: int) -> None:
        """Assign a task to an employee.

        Args:
            task_id: ID of the task to assign.
            employee_id: ID of the employee to assign the task to.

        Raises:
            ValueError: If task or employee not found, task already assigned,
                       or employee has too many active tasks.
        """
        task = store.tasks.get(task_id)
        if not task:
            raise ValueError("Task not found")
        
        employee = store.employees.get(employee_id)
        if not employee:
            raise ValueError("Employee not found")
        
        # Rule: A task can only be assigned to one employee at a time
        if task["assigned_to"] is not None:
            raise ValueError("Task is already assigned to another employee")
        
        # Rule: An employee cannot have more than 3 active tasks
        active_tasks = TaskService.get_active_tasks_for_employee(employee_id)
        if len(active_tasks) >= 3:
            raise ValueError("Employee already has 3 active tasks")
        
        task["assigned_to"] = employee_id
    
    @staticmethod
    def get_active_tasks_for_employee(employee_id: int) -> List[dict]:
        """Get all active tasks assigned to an employee.

        Args:
            employee_id: ID of the employee.

        Returns:
            List[dict]: List of active tasks for the employee.
        """
        return [
            task for task in store.tasks.values()
            if task["assigned_to"] == employee_id and task["status"] == "pending"
        ]
    
    @staticmethod
    def get_tasks_for_employee(employee_id: int) -> List[dict]:
        """Get all tasks assigned to an employee.

        Args:
            employee_id: ID of the employee.

        Returns:
            List[dict]: List of all tasks for the employee.
        """
        return [
            task for task in store.tasks.values()
            if task["assigned_to"] == employee_id
        ]
    
    @staticmethod
    def unassign_task(task_id: int) -> None:
        """Unassign a task from an employee.

        Args:
            task_id: ID of the task to unassign.

        Raises:
            ValueError: If task not found.
        """
        task = store.tasks.get(task_id)
        if not task:
            raise ValueError("Task not found")
        
        task["assigned_to"] = None
    
    @staticmethod
    def complete_task(task_id: int) -> None:
        """Mark a task as completed.

        Args:
            task_id: ID of the task to complete.

        Raises:
            ValueError: If task not found.
        """
        task = store.tasks.get(task_id)
        if not task:
            raise ValueError("Task not found")
        
        task["status"] = "completed"


class EmployeeService:
    """Service handling employee-related operations."""
    
    @staticmethod
    def create_employee(name: str) -> dict:
        """Create a new employee.

        Args:
            name: Name of the employee.

        Returns:
            dict: The created employee with auto-generated id.
        """
        store.employee_counter += 1
        employee = {
            "id": store.employee_counter,
            "name": name
        }
        store.employees[store.employee_counter] = employee
        return employee
    
    @staticmethod
    def get_employees() -> List[dict]:
        """Get all employees.

        Returns:
            List[dict]: List of all employees.
        """
        return list(store.employees.values())
    
    @staticmethod
    def get_employee(employee_id: int) -> Optional[dict]:
        """Get an employee by ID.

        Args:
            employee_id: ID of the employee to retrieve.

        Returns:
            dict: The employee if found, None otherwise.
        """
        return store.employees.get(employee_id)

    