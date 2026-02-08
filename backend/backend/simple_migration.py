#!/usr/bin/env python
"""
Simple migration script to create the new Conversation and Message tables.
This bypasses the async engine issues by directly using the existing sync engine.
"""

import os
import sys

# Add the backend directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def create_tables_directly():
    """Create tables using the sync engine directly."""
    print("Creating database tables directly...")

    # Import and set up the database
    # Use the DATABASE_URL from environment, defaulting to a test SQLite DB for migration
    if 'DATABASE_URL' not in os.environ:
        os.environ['DATABASE_URL'] = 'sqlite:///./todo_test.db'

    # Import models first to register them with SQLModel
    from models import User, Task, Conversation, Message

    # Import and use the sync engine directly
    from sqlalchemy import create_engine
    from sqlmodel import SQLModel

    # Use the same database URL as configured
    database_url = os.getenv("DATABASE_URL", "sqlite:///./todo_test.db")

    # Create sync engine (similar to what's in db.py)
    sync_engine = create_engine(database_url)

    # Create all tables
    SQLModel.metadata.create_all(bind=sync_engine)

    print("Database tables created successfully!")
    print("- Users table")
    print("- Tasks table")
    print("- Conversations table")
    print("- Messages table")
    print(f"Database file: {database_url}")

if __name__ == "__main__":
    create_tables_directly()