from db import create_tables_sync

print("Creating database tables...")
try:
    create_tables_sync()
    print("Tables created successfully!")
except Exception as e:
    print(f"Error creating tables: {e}")
    import traceback
    traceback.print_exc()