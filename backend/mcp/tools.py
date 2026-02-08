"""MCP tools for the Todo AI Chatbot."""
from typing import List, Optional
from sqlmodel import Session, select
from models import Task, Conversation, Message, User
from .utils import validate_user_access


def add_task(session: Session, user_id: str, title: str, description: Optional[str] = None) -> Task:
    """
    Add a new task for the user.

    Args:
        session: Database session
        user_id: ID of the user adding the task
        title: Title of the task
        description: Optional description of the task

    Returns:
        The created Task object
    """
    # Validate that the user can perform this action
    # In this case, any authenticated user can add tasks to their own account
    # The validation happens implicitly by assigning the user_id

    task = Task(
        title=title,
        description=description,
        user_id=user_id
    )

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


def list_tasks(session: Session, user_id: str, completed: Optional[bool] = None) -> List[Task]:
    """
    List tasks for the user, with optional filtering by completion status.

    Args:
        session: Database session
        user_id: ID of the user whose tasks to list
        completed: Optional filter for completion status (None = all, True = completed, False = pending)

    Returns:
        List of Task objects
    """
    # Verify the user can access these tasks
    if not validate_user_access(user_id, user_id):
        raise ValueError("Unauthorized access attempt")

    query = select(Task).where(Task.user_id == user_id)

    if completed is not None:
        query = query.where(Task.completed == completed)

    tasks = session.exec(query).all()
    return tasks


def complete_task(session: Session, user_id: str, task_id: int) -> Task:
    """
    Mark a task as completed.

    Args:
        session: Database session
        user_id: ID of the user who owns the task
        task_id: ID of the task to complete

    Returns:
        The updated Task object
    """
    # Get the task
    task = session.get(Task, task_id)

    if not task:
        raise ValueError(f"Task with ID {task_id} not found")

    # Verify the user owns this task
    if not validate_user_access(user_id, task.user_id):
        raise ValueError("Unauthorized access attempt")

    # Update the task
    task.completed = True
    session.add(task)
    session.commit()
    session.refresh(task)

    return task


def update_task(session: Session, user_id: str, task_id: int, title: Optional[str] = None, description: Optional[str] = None, completed: Optional[bool] = None) -> Task:
    """
    Update an existing task.

    Args:
        session: Database session
        user_id: ID of the user who owns the task
        task_id: ID of the task to update
        title: New title for the task (optional)
        description: New description for the task (optional)
        completed: New completion status for the task (optional)

    Returns:
        The updated Task object
    """
    # Get the task
    task = session.get(Task, task_id)

    if not task:
        raise ValueError(f"Task with ID {task_id} not found")

    # Verify the user owns this task
    if not validate_user_access(user_id, task.user_id):
        raise ValueError("Unauthorized access attempt")

    # Update the task properties if provided
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if completed is not None:
        task.completed = completed

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


def delete_task(session: Session, user_id: str, task_id: int) -> bool:
    """
    Delete a task.

    Args:
        session: Database session
        user_id: ID of the user who owns the task
        task_id: ID of the task to delete

    Returns:
        True if the task was successfully deleted, False otherwise
    """
    # Get the task
    task = session.get(Task, task_id)

    if not task:
        raise ValueError(f"Task with ID {task_id} not found")

    # Verify the user owns this task
    if not validate_user_access(user_id, task.user_id):
        raise ValueError("Unauthorized access attempt")

    # Delete the task
    session.delete(task)
    session.commit()

    return True


def find_tasks_by_title(session: Session, user_id: str, title_fragment: str) -> List[Task]:
    """
    Find tasks by a fragment of their title.

    Args:
        session: Database session
        user_id: ID of the user whose tasks to search
        title_fragment: Fragment of the title to search for

    Returns:
        List of Task objects that match the title fragment
    """
    # Verify the user can access these tasks
    if not validate_user_access(user_id, user_id):
        raise ValueError("Unauthorized access attempt")

    # Search for tasks with the title fragment (case-insensitive)
    tasks = session.exec(
        select(Task)
        .where(Task.user_id == user_id)
        .where(Task.title.ilike(f"%{title_fragment}%"))
    ).all()

    return tasks


def handle_ambiguous_task_reference(session: Session, user_id: str, task_identifier: str) -> List[Task]:
    """
    Handle ambiguous task references by finding all possible matching tasks.

    Args:
        session: Database session
        user_id: ID of the user whose tasks to search
        task_identifier: Identifier that might refer to multiple tasks (e.g., "task 3" when multiple tasks exist)

    Returns:
        List of Task objects that match the identifier
    """
    # Verify the user can access these tasks
    if not validate_user_access(user_id, user_id):
        raise ValueError("Unauthorized access attempt")

    # First, try to see if it's a numeric identifier (e.g., "3")
    try:
        task_num = int(task_identifier)
        # Get all tasks for the user ordered by creation date
        all_tasks = session.exec(
            select(Task)
            .where(Task.user_id == user_id)
            .order_by(Task.created_at)
        ).all()

        # Check if the numeric identifier corresponds to a specific task position
        if 1 <= task_num <= len(all_tasks):
            return [all_tasks[task_num - 1]]  # Return the specific task at that position
        else:
            # If the number is out of range, return empty list
            return []
    except ValueError:
        # If not a number, treat as a title fragment
        return find_tasks_by_title(session, user_id, task_identifier)


def validate_message_payload(content: str, max_length: int = 10000) -> bool:
    """
    Validate message payload to prevent oversized requests.

    Args:
        content: Content of the message
        max_length: Maximum allowed length in characters

    Returns:
        True if valid, raises ValueError if invalid
    """
    if len(content) > max_length:
        raise ValueError(f"Message content exceeds maximum length of {max_length} characters. Current length: {len(content)}")

    return True