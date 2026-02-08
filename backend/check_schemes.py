from passlib.registry import list_crypt_handlers
from passlib.context import CryptContext

print("Available handlers:", list_crypt_handlers())

# Try using argon2 which is a modern alternative to bcrypt
available_handlers = list_crypt_handlers()

# Check for alternatives
if 'argon2' in available_handlers:
    print("Trying argon2...")
    try:
        pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")
        hashed = pwd_context.hash("test")
        print("Argon2 works!")
    except Exception as e:
        print(f"Argon2 failed: {e}")
elif 'sha256_crypt' in available_handlers:
    print("Trying sha256_crypt...")
    try:
        pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")
        hashed = pwd_context.hash("test")
        print("SHA256 crypt works!")
    except Exception as e:
        print(f"SHA256 crypt failed: {e}")
elif 'bcrypt' in available_handlers:
    print("bcrypt is available, but we know it has issues. Let's try to handle the specific issue...")
else:
    print("Available handlers:", available_handlers)