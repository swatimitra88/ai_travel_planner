"""
Context extractor — parses user messages to extract structured travel preferences.
Uses a lightweight OpenAI call to pull out budget, destination type, group size, dates, etc.
"""
import json
import time
from typing import Dict, Any
from openai import AsyncOpenAI

from app.core.config import settings
from app.core.logging import get_logger
from app.services.atlas import calculate_cost, log_ai_cost

logger = get_logger(__name__)
client = AsyncOpenAI(api_key=settings.openai_api_key)

KNOWN_REGIONS = [
    "Southeast Asia", "South Asia", "East Asia", "Europe", "Middle East",
    "Africa", "North America", "South America", "Oceania",
    "India", "Domestic India"
]

EXTRACTION_SYSTEM_PROMPT = f"""You are a data extraction assistant. Extract structured information from a traveler's message.

Return ONLY valid JSON. Extract these fields when mentioned (use null if not mentioned):
{{
  "user_name": <first name string or null>,
  "budget_total": <total trip budget in INR as integer, or null>,
  "budget_per_person": <per-person budget in INR as integer, or null>,
  "num_travelers": <integer number of people or null>,
  "duration_days": <integer number of days or null>,
  "travel_style": <"BUDGET"|"MID_RANGE"|"LUXURY" or null>,
  "destination_type": <"Beach"|"Mountain"|"City"|"Adventure"|"Cultural"|"Wildlife" or null>,
  "preferred_regions": <array from this list only: {json.dumps(KNOWN_REGIONS)} or null>,
  "travel_dates": <string like "December 2025" or "Jan-Feb" or null>,
  "trip_purpose": <"HONEYMOON"|"FAMILY"|"SOLO"|"FRIENDS"|"CORPORATE" or null>,
  "visa_preference": <"VISA_FREE"|"ANY" or null>,
  "trip_stage": <"EXPLORING"|"PLANNING"|"SHORTLISTED"|"READY_TO_BOOK" or null>
}}

Rules:
- user_name: Extract first name only when user introduces themselves. "I'm Priya" → "Priya"
- Convert "1 lakh" → 100000, "50k" → 50000, "1.5L" → 150000
- "budget trip", "backpacking" → travel_style: "BUDGET"
- "comfortable", "mid-range" → travel_style: "MID_RANGE"
- "luxury", "5-star" → travel_style: "LUXURY"
- "beach", "island" → destination_type: "Beach"
- "honeymoon", "anniversary" → trip_purpose: "HONEYMOON"
- "with family", "kids" → trip_purpose: "FAMILY"
- "solo trip" → trip_purpose: "SOLO"
- "with friends", "group trip" → trip_purpose: "FRIENDS"
- Budget rules: "budget of X", "under X", "around X" → budget_total = X
- "per person" modifier → budget_per_person
- Only extract what's explicitly stated — don't infer
- Return null for any field not mentioned
"""


async def extract_context(
    user_message: str,
    conversation_history: list,
    session_id: str
) -> Dict[str, Any]:
    model = "gpt-4o-mini"

    recent = conversation_history[-6:] if len(conversation_history) > 6 else conversation_history
    history_text = ""
    if recent:
        history_text = "\n\nRecent conversation:\n" + "\n".join(
            f"{m['role'].upper()}: {m['content'][:200]}" for m in recent
        )

    start = time.time()

    try:
        response = await client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": EXTRACTION_SYSTEM_PROMPT},
                {"role": "user", "content": f"Extract from this message:{history_text}\n\nCURRENT MESSAGE: {user_message}"}
            ],
            max_tokens=300,
            temperature=0,
            response_format={"type": "json_object"}
        )

        duration_ms = (time.time() - start) * 1000
        log_ai_cost(model, response.usage.prompt_tokens, response.usage.completion_tokens,
                    duration_ms, f"{session_id}:extract")

        parsed = json.loads(response.choices[0].message.content)
        extracted = {k: v for k, v in parsed.items() if v is not None}

        if extracted:
            logger.info("context_extracted", session_id=session_id, fields=list(extracted.keys()))

        return extracted

    except Exception as e:
        logger.warning("context_extraction_failed", session_id=session_id, error=str(e))
        return {}


def merge_context(existing: Dict[str, Any], new_fields: Dict[str, Any]) -> Dict[str, Any]:
    """Merge new extracted fields into existing context. Lists are unioned, not replaced."""
    merged = dict(existing)

    for key, value in new_fields.items():
        if key == "preferred_regions" and isinstance(value, list):
            current = merged.get(key) or []
            merged[key] = list(dict.fromkeys(current + value))
        else:
            merged[key] = value

    return merged
