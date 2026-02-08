"""Utility functions for MCP tools."""

def validate_user_access(user_id: str, target_user_id: str) -> bool:
    """Validate that the authenticated user can access the target resource."""
    return user_id == target_user_id