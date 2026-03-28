"""
Chat API endpoints with SSE streaming.
Main entry point for the Atlas travel planner chatbot.
"""
import json
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from typing import AsyncGenerator

from app.core.database import get_db
from app.core.logging import get_logger
from app.schemas.chat import ChatMessageRequest, StreamEvent, StreamEventType
from app.services.session import (
    get_or_create_session, get_session_history, save_message,
    get_session_context, has_enough_context
)
from sqlalchemy.orm.attributes import flag_modified
from app.services.rag import search_destinations, build_destination_context, get_destination_cards
from app.services.atlas import build_system_prompt, stream_atlas_response
from app.services.budget import calculate_budget_breakdown
from app.services.context_extractor import extract_context, merge_context
from app.core.conversation_log import log_turn, log_session_start

router = APIRouter(prefix="/chat", tags=["chat"])
logger = get_logger(__name__)


async def sse_generator(
    message: str,
    session_key: str,
    db: AsyncSession
) -> AsyncGenerator[str, None]:
    try:
        # 1. Load/create session
        session = await get_or_create_session(db, session_key)
        context = get_session_context(session)

        # 2. Emit session init
        is_new_session = not bool(session.messages)
        log_session_start(session.session_key, is_new=is_new_session)
        yield format_sse(StreamEvent(
            event=StreamEventType.SESSION_INIT,
            data={
                "session_key": session.session_key,
                "trip_stage": session.trip_stage,
                "user_name": (session.user_context or {}).get("user_name")
            }
        ))

        # 3. Save user message
        log_turn(session.session_key, "user", message)
        await save_message(db, session, "user", message)

        # 4. Extract context
        history = await get_session_history(session)
        new_fields = await extract_context(message, history, session.session_key)
        if new_fields:
            session.user_context = merge_context(session.user_context or {}, new_fields)
            flag_modified(session, "user_context")
            if "trip_stage" in new_fields:
                session.trip_stage = new_fields["trip_stage"]
            context = get_session_context(session)
            if "user_name" in new_fields and new_fields["user_name"]:
                yield format_sse(StreamEvent(
                    event=StreamEventType.SESSION_INIT,
                    data={
                        "session_key": session.session_key,
                        "trip_stage": session.trip_stage,
                        "user_name": new_fields["user_name"]
                    }
                ))

        # 5. RAG: search destinations if enough context
        destination_context = ""
        destinations = []
        if has_enough_context(context):
            destinations = await search_destinations(db, context, limit=5)
            destination_context = build_destination_context(destinations)
            logger.info(
                "rag_context_built",
                session_key=session.session_key,
                destinations_found=len(destinations)
            )

        # 6. Build system prompt
        system_prompt = build_system_prompt(destination_context, context)

        # 7. Stream Atlas's response
        full_response = ""
        destination_ids_mentioned = []
        quick_replies = []

        async for event in stream_atlas_response(
            user_message=message,
            history=history,
            system_prompt=system_prompt,
            session_id=session.session_key
        ):
            if event.event == StreamEventType.TEXT:
                yield format_sse(event)

            elif event.event == StreamEventType.DESTINATION_CARDS:
                destination_ids_mentioned = event.data.get("destination_ids", [])
                if destination_ids_mentioned:
                    cards = await get_destination_cards(db, destination_ids_mentioned)
                    yield format_sse(StreamEvent(
                        event=StreamEventType.DESTINATION_CARDS,
                        data={"cards": [c.model_dump() for c in cards]}
                    ))

            elif event.event == StreamEventType.QUICK_REPLIES:
                quick_replies = event.data.get("options", [])
                yield format_sse(event)

            elif event.event == StreamEventType.TRIP_BOOKING:
                yield format_sse(event)

            elif event.event == StreamEventType.DONE:
                full_response = event.data.get("full_text", "")
                input_tok = event.data.get("input_tokens", 0)
                output_tok = event.data.get("output_tokens", 0)
                cost = event.data.get("cost_usd", 0)
                await save_message(
                    db, session, "assistant", full_response,
                    metadata={
                        "destination_ids": destination_ids_mentioned,
                        "quick_replies": quick_replies,
                        "input_tokens": input_tok,
                        "output_tokens": output_tok,
                        "cost_usd": cost
                    }
                )
                log_turn(
                    session.session_key, "assistant", full_response,
                    cost_usd=cost, input_tokens=input_tok, output_tokens=output_tok,
                    destinations_found=len(destinations)
                )
                log_turn(session.session_key, "context", "", context=dict(session.user_context or {}))
                yield format_sse(event)

            elif event.event == StreamEventType.ERROR:
                yield format_sse(event)
                return

        # 8. Budget breakdown if applicable
        if (context.budget_total and context.num_travelers and context.duration_days and
                any(kw in message.lower() for kw in ["budget", "cost", "spend", "afford", "price", "how much"])):
            breakdown = calculate_budget_breakdown(
                total_budget=context.budget_total,
                num_travelers=context.num_travelers,
                duration_days=context.duration_days,
                travel_style=context.travel_style or "MID_RANGE"
            )
            yield format_sse(StreamEvent(
                event=StreamEventType.BUDGET_BREAKDOWN,
                data=breakdown.model_dump()
            ))

        await db.commit()

    except Exception as e:
        logger.error("sse_generator_error", error=str(e), exc_info=True)
        yield format_sse(StreamEvent(
            event=StreamEventType.ERROR,
            data={"message": "Something went wrong. Please try again."}
        ))


def format_sse(event: StreamEvent) -> str:
    data = json.dumps({"event": event.event, "data": event.data})
    return f"data: {data}\n\n"


@router.post("/message")
async def send_message(
    request: ChatMessageRequest,
    db: AsyncSession = Depends(get_db)
):
    """Main chat endpoint. Streams Atlas's response via SSE."""
    return StreamingResponse(
        sse_generator(
            message=request.message,
            session_key=request.session_id,
            db=db
        ),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive"
        }
    )


@router.get("/session/{session_key}")
async def get_session(session_key: str, db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select as sa_select
    from app.models.user import AtlasSession

    result = await db.execute(
        sa_select(AtlasSession).where(AtlasSession.session_key == session_key)
    )
    session = result.scalar_one_or_none()

    if not session:
        return {"session_key": session_key, "history": [], "message_count": 0, "context": {}}

    context = get_session_context(session)
    return {
        "session_key": session.session_key,
        "trip_stage": session.trip_stage,
        "context": context.model_dump(),
        "message_count": len(session.messages or []),
        "history": session.messages or []
    }


@router.delete("/session/{session_key}")
async def clear_session(session_key: str, db: AsyncSession = Depends(get_db)):
    from sqlalchemy import update
    from app.models.user import AtlasSession

    await db.execute(
        update(AtlasSession)
        .where(AtlasSession.session_key == session_key)
        .values(is_active=False)
    )
    await db.commit()
    return {"status": "ok", "message": "Session cleared"}
