from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from app.services.task_service import TaskService
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.api.deps import get_task_service

router = APIRouter()

@router.get(
    "/tasks",
    response_model=List[TaskResponse],
    summary="Get all tasks",
    description="Retrieve all tasks with optional filtering and pagination"
)
async def get_tasks(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Number of items to return"),
    completed: Optional[bool] = Query(None, description="Filter by completion status"),
    task_service: TaskService = Depends(get_task_service)
):
    """
    Get all tasks with optional filtering.
    
    - **skip**: Number of tasks to skip (for pagination)
    - **limit**: Number of tasks to return (1-1000)
    - **completed**: Filter by completion status
    """
    tasks = task_service.get_all_tasks()
    
    # Apply filters
    if completed is not None:
        tasks = [task for task in tasks if task.is_completed == completed]
    
    return tasks[skip:skip + limit]

@router.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    summary="Get task by ID",
    responses={
        404: {"description": "Task not found"}
    }
)
async def get_task(
    task_id: int,
    task_service: TaskService = Depends(get_task_service)
):
    """
    Get a specific task by its ID.
    
    - **task_id**: The ID of the task to retrieve
    """
    task = task_service.get_task_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    return task

@router.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task"
)
async def create_task(
    task_data: TaskCreate,
    task_service: TaskService = Depends(get_task_service)
):
    """
    Create a new task.
    
    - **title**: Task title (required)
    - **description**: Optional description
    - **due_date**: Optional due date
    - **priority**: Task priority (low/medium/high)
    - **category**: Optional category
    """
    try:
        return task_service.create_task(task_data.model_dump())
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.put(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    summary="Update a task",
    responses={
        404: {"description": "Task not found"}
    }
)
async def update_task(
    task_id: int,
    task_data: TaskUpdate,
    task_service: TaskService = Depends(get_task_service)
):
    """
    Update an existing task.
    
    - **task_id**: The ID of the task to update
    - **task_data**: Updated task data
    """
    try:
        task = task_service.update_task(task_id, task_data.model_dump(exclude_unset=True))
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with ID {task_id} not found"
            )
        return task
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    responses={
        404: {"description": "Task not found"}
    }
)
async def delete_task(
    task_id: int,
    task_service: TaskService = Depends(get_task_service)
):
    """
    Delete a task by ID.
    
    - **task_id**: The ID of the task to delete
    """
    success = task_service.delete_task(task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )

@router.post(
    "/tasks/{task_id}/complete",
    response_model=TaskResponse,
    summary="Mark task as completed",
    responses={
        404: {"description": "Task not found"}
    }
)
async def complete_task(
    task_id: int,
    task_service: TaskService = Depends(get_task_service)
):
    """
    Mark a task as completed.
    
    - **task_id**: The ID of the task to complete
    """
    task = task_service.complete_task(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    return task

@router.post(
    "/tasks/close-overdue",
    response_model=dict,
    summary="Close overdue tasks automatically"
)
async def close_overdue_tasks(
    task_service: TaskService = Depends(get_task_service)
):
    """
    Automatically close all overdue tasks.
    
    This endpoint finds all tasks that are overdue and marks them as completed.
    """
    closed_count = task_service.close_overdue_tasks()
    return {
        "message": f"Closed {closed_count} overdue tasks",
        "closed_count": closed_count
    }