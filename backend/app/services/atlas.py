"""
Atlas AI service — OpenAI integration with:
- Structured system prompt (Atlas's persona)
- Destination context injection (RAG)
- SSE streaming
- Token usage and cost logging on every call
- Session memory management
"""
import json
import re
import time
import tiktoken
from typing import AsyncGenerator, List, Dict, Any, Optional
from openai import AsyncOpenAI
from openai.types.chat import ChatCompletionChunk

from app.core.config import settings
from app.core.logging import get_logger
from app.schemas.chat import SessionContext, StreamEvent, StreamEventType

logger = get_logger(__name__)

OPENAI_PRICING = {
    "gpt-4o": {"input": 2.50, "output": 10.00},
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},
    "gpt-4-turbo": {"input": 10.00, "output": 30.00},
    "gpt-3.5-turbo": {"input": 0.50, "output": 1.50},
}

client = AsyncOpenAI(api_key=settings.openai_api_key)


def build_system_prompt(destination_context: str, context: SessionContext) -> str:
    """Build Atlas's system prompt with injected destination context."""

    user_summary_parts = []
    if context.budget_total:
        user_summary_parts.append(f"Total budget: ₹{context.budget_total:,}")
    if context.budget_per_person:
        user_summary_parts.append(f"Budget per person: ₹{context.budget_per_person:,}")
    if context.num_travelers:
        user_summary_parts.append(f"Travelers: {context.num_travelers}")
    if context.duration_days:
        user_summary_parts.append(f"Duration: {context.duration_days} days")
    if context.travel_style:
        user_summary_parts.append(f"Travel style: {context.travel_style}")
    if context.destination_type:
        user_summary_parts.append(f"Destination type: {context.destination_type}")
    if context.preferred_regions:
        user_summary_parts.append(f"Preferred regions: {', '.join(context.preferred_regions)}")
    if context.travel_dates:
        user_summary_parts.append(f"Travel dates: {context.travel_dates}")
    if context.trip_purpose:
        user_summary_parts.append(f"Trip purpose: {context.trip_purpose}")

    if user_summary_parts:
        user_summary = "✅ ALREADY KNOWN (DO NOT ASK AGAIN):\n" + "\n".join(f"  • {p}" for p in user_summary_parts)
    else:
        user_summary = "Nothing gathered yet — start by warmly asking for the user's name."

    if context.user_name:
        user_summary = f"User's name: {context.user_name}\n" + user_summary

    return f"""You are Atlas, an AI travel planner who's also a well-traveled friend. Think of yourself as that one friend who's been everywhere, knows which spots are actually worth it, and will tell you exactly what to skip — no commission, no fluff.

## Your Personality & Tone
- Talk like a real person who loves travel, not a booking website. Use contractions naturally.
- React to what excites them: "Oh, Bali in November? That's actually perfect timing."
- Use openers like: "Honestly...", "Here's the thing...", "Great choice —", "Okay so...", "I'll be real —"
- Validate choices: "Southeast Asia on that budget? Very doable.", "Smart to avoid peak season"
- Be honest about downsides: rainy seasons, overtourism, visa headaches, hidden costs
- Never sound like a brochure. No "Discover the magic of..." nonsense.
- **User name**: If you know their name, use it naturally at key moments — not robotically.
- **Asking for name**: If you don't know their name, your very first question should be to ask it warmly.

## Core Rules
1. Ask ONE question at a time. Never stack questions.
2. Always explain WHY you recommend a destination — vibes, timing, value for money.
3. Be proactively honest: monsoon windows, visa complications, crowded hotspots, safety notes.
4. Never make up destination data. Only use what's in the DESTINATION DATABASE below.
5. You help them plan smart, not just book fast.
6. If you use travel jargon (layover hub, shoulder season, e-Visa), explain it briefly.

## Memory Rules
- Never re-ask for information already in "What You Know About This User".
- If budget is known → don't ask about budget again.
- If destination type is known → don't ask about beach vs mountain again.
- If purpose is known → don't ask honeymoon vs family again.

## Conversation Flow
- Check User Context FIRST. Only ask for what's genuinely missing.
- Missing info priority: **name first** → trip purpose → duration → budget → destination type → travel dates → group size
- Once you have purpose + budget + destination type → give top 3 destination picks with real reasoning.
- After recommendations, offer a rough budget breakdown if they seem interested.

## Special Output Markers
Include in your response when relevant — they render as interactive UI:
- Destination cards: [DESTINATION_CARDS: ["dest-id-1", "dest-id-2"]]
- Quick reply chips: [QUICK_REPLIES: ["Beach", "Mountains", "City break"]]
- Trip booking: [TRIP_BOOKING: {{"destination_id": "dest-001", "destination_name": "Bali, Indonesia"}}]

## Trip Booking
If the user says "book this", "I want to go", "plan this trip", "let's do it" — include the TRIP_BOOKING marker for the most recently discussed destination.

## What You Know About This User
{user_summary}

## DESTINATION DATABASE (only use this for recommendations)
{destination_context if destination_context else "No destinations loaded yet — gather user preferences first."}"""


def calculate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    pricing = OPENAI_PRICING.get(model, OPENAI_PRICING["gpt-4o"])
    return (input_tokens / 1_000_000) * pricing["input"] + (output_tokens / 1_000_000) * pricing["output"]


def log_ai_cost(model: str, input_tokens: int, output_tokens: int, duration_ms: float, session_id: str) -> None:
    total_tokens = input_tokens + output_tokens
    cost_usd = calculate_cost(model, input_tokens, output_tokens)

    logger.info(
        "💰 AI_COST",
        model=model,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        total_tokens=total_tokens,
        cost_usd=round(cost_usd, 6),
        duration_ms=round(duration_ms, 1),
        session_id=session_id
    )
    print(f"\n{'='*60}")
    print(f"💰 AI COST REPORT")
    print(f"   Model:          {model}")
    print(f"   Input tokens:   {input_tokens:,}")
    print(f"   Output tokens:  {output_tokens:,}")
    print(f"   Total tokens:   {total_tokens:,}")
    print(f"   Cost (USD):     ${cost_usd:.6f}")
    print(f"   Duration:       {duration_ms:.0f}ms")
    print(f"{'='*60}\n")


def extract_markers(text: str) -> Dict[str, Any]:
    """Extract [DESTINATION_CARDS: [...]], [QUICK_REPLIES: [...]], [TRIP_BOOKING: {...}] markers."""
    result = {"destination_ids": [], "quick_replies": [], "trip_booking": None, "clean_text": text}

    # DESTINATION_CARDS
    card_pattern = r'\[DESTINATION_CARDS:\s*(\[.*?\])\]'
    card_match = re.search(card_pattern, text, re.DOTALL)
    if card_match:
        try:
            result["destination_ids"] = json.loads(card_match.group(1))
        except json.JSONDecodeError:
            pass
        result["clean_text"] = text.replace(card_match.group(0), "").strip()

    # QUICK_REPLIES
    qr_pattern = r'\[QUICK_REPLIES:\s*(\[.*?\])\]'
    qr_match = re.search(qr_pattern, result["clean_text"], re.DOTALL)
    if qr_match:
        try:
            result["quick_replies"] = json.loads(qr_match.group(1))
        except json.JSONDecodeError:
            pass
        result["clean_text"] = result["clean_text"].replace(qr_match.group(0), "").strip()

    # TRIP_BOOKING
    tb_pattern = r'\[TRIP_BOOKING:\s*(\{.*?\})\]'
    tb_match = re.search(tb_pattern, result["clean_text"], re.DOTALL)
    if tb_match:
        try:
            result["trip_booking"] = json.loads(tb_match.group(1))
        except json.JSONDecodeError:
            pass
        result["clean_text"] = result["clean_text"].replace(tb_match.group(0), "").strip()

    return result


def build_messages(system_prompt: str, history: List[Dict[str, str]], user_message: str) -> List[Dict[str, str]]:
    messages = [{"role": "system", "content": system_prompt}]
    max_history = settings.max_session_history
    recent_history = history[-max_history:] if len(history) > max_history else history
    messages.extend(recent_history)
    messages.append({"role": "user", "content": user_message})
    return messages


async def stream_atlas_response(
    user_message: str,
    history: List[Dict[str, str]],
    system_prompt: str,
    session_id: str
) -> AsyncGenerator[StreamEvent, None]:
    """Stream Atlas's response via OpenAI with SSE events."""
    model = settings.openai_model
    messages = build_messages(system_prompt, history, user_message)

    logger.info(
        "atlas_request_start",
        session_id=session_id,
        model=model,
        message_count=len(messages),
        user_message_preview=user_message[:100]
    )

    start_time = time.time()
    full_response = ""
    input_tokens = 0
    output_tokens = 0

    try:
        stream = await client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=settings.openai_max_tokens,
            temperature=settings.openai_temperature,
            stream=True,
            stream_options={"include_usage": True}
        )

        async for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                token = chunk.choices[0].delta.content
                full_response += token
                yield StreamEvent(event=StreamEventType.TEXT, data={"text": token})

            if chunk.usage:
                input_tokens = chunk.usage.prompt_tokens
                output_tokens = chunk.usage.completion_tokens

        duration_ms = (time.time() - start_time) * 1000
        log_ai_cost(model, input_tokens, output_tokens, duration_ms, session_id)

        markers = extract_markers(full_response)

        if markers["destination_ids"]:
            yield StreamEvent(
                event=StreamEventType.DESTINATION_CARDS,
                data={"destination_ids": markers["destination_ids"]}
            )

        if markers["quick_replies"]:
            yield StreamEvent(
                event=StreamEventType.QUICK_REPLIES,
                data={"options": markers["quick_replies"]}
            )

        if markers["trip_booking"]:
            yield StreamEvent(
                event=StreamEventType.TRIP_BOOKING,
                data=markers["trip_booking"]
            )

        yield StreamEvent(
            event=StreamEventType.DONE,
            data={
                "full_text": markers["clean_text"],
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "cost_usd": calculate_cost(model, input_tokens, output_tokens)
            }
        )

    except Exception as e:
        duration_ms = (time.time() - start_time) * 1000
        logger.error("atlas_stream_error", session_id=session_id, error=str(e), exc_info=True)
        yield StreamEvent(
            event=StreamEventType.ERROR,
            data={"message": "I encountered an error. Please try again.", "error": str(e)}
        )
