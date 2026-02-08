from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from datetime import datetime
import uuid
import traceback

from models import Task, User
from schemas.task import TaskCreate, TaskUpdate, TaskRead
from dependencies import get_current_user_with_db, get_db_session
from utils.logging import log_info, log_error, log_warning, log_debug

router = APIRouter(prefix="/{user_id}", tags=["tasks"])

@router.get("/tasks", response_model=List[TaskRead])
async def list_tasks(
    user_id: str,
    current_user: str = Depends(get_current_user_with_db),
    db: AsyncSession = Depends(get_db_session),
    status_filter: Optional[str] = Query(None, alias="status", description="Filter by completion status (all, pending, completed)"),
    sort: Optional[str] = Query("created", description="Sort by field (created, title)")
):
    """
    List user's tasks with optional filtering and sorting.

    Ensures user can only access their own tasks.
    """
    # Verify that the user_id in the path matches the authenticated user
    if user_id != current_user:
        log_error(f"Unauthorized access attempt: path user_id {user_id} != current_user {current_user}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot access another user's tasks"
        )

    log_info(f"Listing tasks for user {user_id}")

    # Build query with user_id filter
    query = select(Task).where(Task.user_id == user_id)

    # Apply status filter if provided
    if status_filter:
        if status_filter.lower() == "completed":
            query = query.where(Task.completed == True)
        elif status_filter.lower() == "pending":
            query = query.where(Task.completed == False)
        elif status_filter.lower() != "all":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid status filter: {status_filter}. Use 'all', 'pending', or 'completed'."
            )

    # Apply sorting
    if sort == "title":
        query = query.order_by(Task.title)
    elif sort == "created":
        query = query.order_by(Task.created_at.desc())
    else:
        # Default sorting by creation date descending
        query = query.order_by(Task.created_at.desc())

    # Execute query
    result = await db.execute(query)
    tasks = result.scalars().all()

    log_info(f"Retrieved {len(tasks)} tasks for user {user_id}")
    return tasks


@router.post("/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id: str,
    task_create: TaskCreate,
    current_user: str = Depends(get_current_user_with_db),
    db: AsyncSession = Depends(get_db_session)
):
    """
    Create a new task for the authenticated user.

    Ensures user can only create tasks for themselves.
    """
    try:
        # Verify that the user_id in the path matches the authenticated user
        if user_id != current_user:
            log_error(f"Unauthorized creation attempt: path user_id {user_id} != current_user {current_user}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: Cannot create task for another user"
            )

        # Validate input based on requirements
        if len(task_create.title) < 1 or len(task_create.title) > 200:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Task title must be between 1 and 200 characters"
            )

        if task_create.description and len(task_create.description) > 1000:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Task description must be 1000 characters or less"
            )

        log_info(f"Creating task for user {user_id}")

        # Create task object
        task = Task(
            title=task_create.title,
            description=task_create.description,
            completed=False,  # Default to not completed
            user_id=user_id,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )

        # Add to database
        db.add(task)
        await db.commit()
        await db.refresh(task)

        log_info(f"Created task {task.id} for user {user_id}")
        return task

    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        # Log unexpected errors
        log_error(f"Unexpected error creating task for user {user_id}: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error occurred while creating task"
        )


@router.get("/tasks/{task_id}", response_model=TaskRead)
async def get_task(
    user_id: str,
    task_id: int,
    current_user: str = Depends(get_current_user_with_db),
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get a specific task by ID.

    Ensures user can only access their own tasks.
    """
    # Verify that the user_id in the path matches the authenticated user
    if user_id != current_user:
        log_error(f"Unauthorized access attempt: path user_id {user_id} != current_user {current_user}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot access another user's task"
        )

    log_info(f"Getting task {task_id} for user {user_id}")

    # Query for the specific task with user_id filter
    query = select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
    result = await db.execute(query)
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found for user {user_id}"
        )

    log_info(f"Retrieved task {task.id} for user {user_id}")
    return task


@router.put("/tasks/{task_id}", response_model=TaskRead)
async def update_task(
    user_id: str,
    task_id: int,
    task_update: TaskUpdate,
    current_user: str = Depends(get_current_user_with_db),
    db: AsyncSession = Depends(get_db_session)
):
    """
    Update a specific task by ID.

    Ensures user can only update their own tasks.
    """
    # Verify that the user_id in the path matches the authenticated user
    if user_id != current_user:
        log_error(f"Unauthorized update attempt: path user_id {user_id} != current_user {current_user}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot update another user's task"
        )

    log_info(f"Updating task {task_id} for user {user_id}")

    # Query for the specific task with user_id filter
    query = select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
    result = await db.execute(query)
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found for user {user_id}"
        )

    # Validate input based on requirements if updating title
    if task_update.title is not None:
        if len(task_update.title) < 1 or len(task_update.title) > 200:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Task title must be between 1 and 200 characters"
            )

    if task_update.description is not None and len(task_update.description) > 1000:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Task description must be 1000 characters or less"
        )

    # Update the task fields
    if task_update.title is not None:
        task.title = task_update.title
    if task_update.description is not None:
        task.description = task_update.description
    if task_update.completed is not None:
        task.completed = task_update.completed

    task.updated_at = datetime.utcnow()

    # Commit changes
    db.add(task)
    await db.commit()
    await db.refresh(task)

    log_info(f"Updated task {task.id} for user {user_id}")
    return task


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: str,
    task_id: int,
    current_user: str = Depends(get_current_user_with_db),
    db: AsyncSession = Depends(get_db_session)
):
    """
    Delete a specific task by ID.

    Ensures user can only delete their own tasks.
    """
    # Verify that the user_id in the path matches the authenticated user
    if user_id != current_user:
        log_error(f"Unauthorized deletion attempt: path user_id {user_id} != current_user {current_user}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot delete another user's task"
        )

    log_info(f"Deleting task {task_id} for user {user_id}")

    # Query for the specific task with user_id filter
    query = select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
    result = await db.execute(query)
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found for user {user_id}"
        )

    # Delete the task
    await db.delete(task)
    await db.commit()

    log_info(f"Deleted task {task_id} for user {user_id}")


@router.patch("/tasks/{task_id}/complete", response_model=TaskRead)
async def toggle_task_completion(
    user_id: str,
    task_id: int,
    current_user: str = Depends(get_current_user_with_db),
    db: AsyncSession = Depends(get_db_session)
):
    """
    Toggle a task's completion status.

    Ensures user can only toggle completion status of their own tasks.
    """
    # Verify that the user_id in the path matches the authenticated user
    if user_id != current_user:
        log_error(f"Unauthorized completion toggle attempt: path user_id {user_id} != current_user {current_user}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot toggle completion status of another user's task"
        )

    log_info(f"Toggling completion for task {task_id} for user {user_id}")

    # Query for the specific task with user_id filter
    query = select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
    result = await db.execute(query)
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found for user {user_id}"
        )

    # Toggle the completion status
    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    # Commit changes
    db.add(task)
    await db.commit()
    await db.refresh(task)

    log_info(f"Toggled completion for task {task.id} (now {task.completed}) for user {user_id}")
    return task