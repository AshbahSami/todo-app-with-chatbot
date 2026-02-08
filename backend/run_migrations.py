#!/usr/bin/env python
"""
Migration script to create the new Conversation and Message tables.
"""

import asyncio


def create_db_and_tables():
    """
    Create all database tables based on SQLModel definitions.
    """
    print("Creating database tables...")

    # Import models to register them with SQLModel metadata
    from models import User, Task, Conversation, Message

    # Import the sync function from db module
    from db import create_tables_sync

    # Call the sync function to create tables
    create_tables_sync()

    print("Database tables created successfully!")
    print("- Users table")
    print("- Tasks table")
    print("- Conversations table")
    print("- Messages table")


if __name__ == "__main__":
    create_db_and_tables()