import logging
from datetime import datetime
import sys
from typing import Optional

# Configure logging
def setup_logging(log_level: str = "INFO"):
    """Set up structured logging for the application"""

    # Create formatter
    formatter = logging.Formatter(
        fmt='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # Get root logger
    logger = logging.getLogger()
    logger.setLevel(log_level)

    # Remove existing handlers to avoid duplicates
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)

    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger

# Initialize the logger
logger = setup_logging()

def log_info(message: str, extra_data: Optional[dict] = None):
    """Log an info message with optional extra data"""
    if extra_data:
        message = f"{message} | Extra data: {extra_data}"
    logger.info(message)

def log_error(message: str, extra_data: Optional[dict] = None, exc_info: bool = False):
    """Log an error message with optional extra data and exception info"""
    if extra_data:
        message = f"{message} | Extra data: {extra_data}"
    logger.error(message, exc_info=exc_info)

def log_warning(message: str, extra_data: Optional[dict] = None):
    """Log a warning message with optional extra data"""
    if extra_data:
        message = f"{message} | Extra data: {extra_data}"
    logger.warning(message)

def log_debug(message: str, extra_data: Optional[dict] = None):
    """Log a debug message with optional extra data"""
    if extra_data:
        message = f"{message} | Extra data: {extra_data}"
    logger.debug(message)