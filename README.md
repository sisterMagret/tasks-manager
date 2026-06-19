# Task Assignment API

A simple task assignment API built with FastAPI.

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the API:

   ```bash
   uvicorn src.main:app --reload
   ```

3. Open <http://localhost:8000> in your browser to test the API

## API Endpoints

- `POST /tasks/` - Create a task
- `GET /tasks/` - List all tasks
- `POST /employees/` - Create an employee
- `GET /employees/` - List all employees
- `POST /tasks/assign` - Assign task to employee
- `GET /employees/{id}/tasks` - Get tasks for an employee
- `POST /tasks/{id}/complete` - Mark task as completed
- `POST /tasks/{id}/unassign` - Unassign a task

## Business Rules

- A task can only be assigned to one employee at a time
- An employee cannot have more than 3 active tasks
