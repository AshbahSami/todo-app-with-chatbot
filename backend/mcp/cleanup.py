"""Utilities for cleaning up expired conversations."""
from sqlmodel import Session, select
from datetime import datetime, timedelta
from ..models import Conversation, Message


def cleanup_expired_conversations(session: Session, days_old: int = 30) -> int:
    """
    Delete conversations that are older than the specified number of days.

    Args:
        session: Database session
        days_old: Number of days after which conversations are considered expired

    Returns:
        Number of conversations deleted
    """
    cutoff_date = datetime.utcnow() - timedelta(days=days_old)

    # Find expired conversations
    expired_conversations = session.exec(
        select(Conversation)
        .where(Conversation.updated_at < cutoff_date)
    ).all()

    # Delete each expired conversation (and its messages will be cascade deleted if configured)
    deleted_count = 0
    for conversation in expired_conversations:
        session.delete(conversation)
        deleted_count += 1

    session.commit()

    return deleted_count


def get_expired_conversations(session: Session, days_old: int = 30) -> list:
    """
    Get a list of conversations that are older than the specified number of days.

    Args:
        session: Database session
        days_old: Number of days after which conversations are considered expired

    Returns:
        List of expired conversations
    """
    cutoff_date = datetime.utcnow() - timedelta(days=days_old)

    expired_conversations = session.exec(
        select(Conversation)
        .where(Conversation.updated_at < cutoff_date)
    ).all()

    return expired_conversations