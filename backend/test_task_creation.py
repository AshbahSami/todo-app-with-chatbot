#!/usr/bin/env python
"""Test script to debug task creation issue"""

import asyncio
from sqlmodel.ext.asyncio.session import AsyncSession
from models import User, Task
from dependencies import get_db_session, create_access_token, pwd_context
from db import AsyncSessionLocal
from datetime import datetime, UTC
from uuid import uuid4

async def test_task_creation():
    """Test creating a task directly in the database"""
    async with AsyncSessionLocal() as session:
        # Create a test user
        user_id = str(uuid4())
        test_user = User(
            id=user_id,
            email=f"test_{uuid4()}@example.com",
            name="Test User",
            hashed_password=pwd_context.hash("password123")
        )
        session.add(test_user)
        await session.commit()
        await session.refresh(test_user)
        
        print(f"Created test user: {user_id}")
        
        # Now try to create a task for this user
        try:
            task = Task(
                title="Test Task",
                description="This is a test task",
                completed=False,
                user_id=user_id,
                created_at=datetime.now(UTC),
                updated_at=datetime.now(UTC)
            )
            session.add(task)
            await session.commit()
            await session.refresh(task)
            
            print(f"Created task: {task.id}")
            print(f"Task details: ID={task.id}, Title={task.title}, User_ID={task.user_id}")
            
        except Exception as e:
            print(f"Error creating task: {str(e)}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_task_creation())