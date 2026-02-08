#!/usr/bin/env python3
"""Script to check the actual database schema for the user table"""

import asyncio
from sqlalchemy import text
from db import engine

async def check_user_table_schema():
    """Check the actual columns in the user table"""
    async with engine.begin() as conn:
        # Query to get column information for the user table
        result = await conn.execute(text("""
            SELECT column_name, data_type, is_nullable
            FROM information_schema.columns
            WHERE table_name = 'user'
            ORDER BY ordinal_position;
        """))

        columns = result.fetchall()
        print("Columns in 'user' table:")
        for col in columns:
            print(f"  {col[0]}: {col[1]}, nullable: {col[2]}")

if __name__ == "__main__":
    asyncio.run(check_user_table_schema())