#!/usr/bin/env python3
"""Script to manually add the missing name column to the user table"""

import asyncio
from sqlalchemy import text
from db import engine

async def add_name_column():
    """Add the missing name column to the user table"""
    async with engine.begin() as conn:
        # Add the name column to the user table
        await conn.execute(text("ALTER TABLE \"user\" ADD COLUMN IF NOT EXISTS name VARCHAR NOT NULL DEFAULT ''"))
        print("Added name column to user table")

if __name__ == "__main__":
    asyncio.run(add_name_column())