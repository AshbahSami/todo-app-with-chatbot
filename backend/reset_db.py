#!/usr/bin/env python
"""Script to reset the database tables with correct schema"""

import asyncio
from sqlmodel import SQLModel
from db import sync_engine  # Use sync engine for this operation

def reset_database():
    """Drop and recreate all tables with correct schema using sync operations"""
    print("Dropping existing tables...")
    # Drop all tables using sync engine
    SQLModel.metadata.drop_all(sync_engine)

    print("Creating new tables with correct schema...")
    # Create all tables using sync engine
    SQLModel.metadata.create_all(sync_engine)

    print("Database reset complete!")

if __name__ == "__main__":
    reset_database()