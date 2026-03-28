"""
Session management service for Atlas conversation sessions.
"""
import uuid
from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm.attributes import flag_modified

from app.models.user import AtlasSession, AtlasMessage
from app.schemas.chat import SessionContext
from app.core.logging import get_logger

logger = get_logger(__name__)


async def get_or_create_session(
    db: AsyncSession,
    session_key: Optional[str] = None
) -> AtlasSession:
    if session_key:
        result = await db.execute(
            select(AtlasSession)
            .where(AtlasSession.session_key == session_key)
            .where(AtlasSession.is_active == True)
        )
        session = result.scalar_one_or_none()
        if session:
            logger.info("session_resumed", session_key=session_key)
            return session

    new_key = session_key or str(uuid.uuid4())
    session = AtlasSession(
        session_key=new_key,
        messages=[],
        user_context={},
        trip_stage="EXPLORING",
        shortlisted_destination_ids=[]
    )
    db.add(session)
    await db.flush()

    logger.info("session_created", session_key=new_key)
    return session


async def get_session_history(session: AtlasSession) -> List[Dict[str, str]]:
    history = []
    for msg in (session.messages or []):
        if msg.get("role") in ("user", "assistant"):
            history.append({"role": msg["role"], "content": msg["content"]})
    return history


async def save_message(
    db: AsyncSession,
    session: AtlasSession,
    role: str,
    content: str,
    metadata: Optional[Dict[str, Any]] = None
) -> None:
    message_entry = {"role": role, "content": content, "metadata": metadata or {}}
    current_messages = list(session.messages or [])
    current_messages.append(message_entry)
    session.messages = current_messages
    flag_modified(session, "messages")

    msg = AtlasMessage(
        session_id=session.id,
        role=role,
        content=content,
        msg_metadata=metadata or {}
    )
    db.add(msg)


def get_session_context(session: AtlasSession) -> SessionContext:
    ctx = session.user_context or {}
    return SessionContext(
        user_name=ctx.get("user_name"),
        budget_total=ctx.get("budget_total"),
        budget_per_person=ctx.get("budget_per_person"),
        num_travelers=ctx.get("num_travelers"),
        duration_days=ctx.get("duration_days"),
        travel_style=ctx.get("travel_style"),
        destination_type=ctx.get("destination_type"),
        preferred_regions=ctx.get("preferred_regions"),
        travel_dates=ctx.get("travel_dates"),
        trip_purpose=ctx.get("trip_purpose"),
        visa_preference=ctx.get("visa_preference"),
        trip_stage=session.trip_stage or "EXPLORING"
    )


def has_enough_context(context: SessionContext) -> bool:
    """Minimum: budget OR destination type OR region to search."""
    return bool(context.budget_per_person or context.budget_total or
                context.destination_type or context.preferred_regions)
