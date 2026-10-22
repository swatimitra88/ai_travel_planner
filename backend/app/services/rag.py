"""
RAG service — queries the destinations database and builds rich context for Atlas's prompts.
"""
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func, desc
from sqlalchemy.orm import selectinload

from app.models.destination import Destination, TravelPackage
from app.schemas.chat import SessionContext, DestinationCardData
from app.core.logging import get_logger

logger = get_logger(__name__)


async def search_destinations(
    db: AsyncSession,
    context: SessionContext,
    limit: int = 5
) -> List[Destination]:
    """Search destinations based on user context."""
    query = (
        select(Destination)
        .options(
            selectinload(Destination.media_assets),
            selectinload(Destination.packages)
        )
        .where(Destination.listing_status == "LIVE")
    )

    filters = []

    # Budget filter
    if context.budget_per_person:
        filters.append(Destination.budget_per_person_min <= context.budget_per_person)

    # Destination type filter
    if context.destination_type:
        filters.append(Destination.destination_type.ilike(f"%{context.destination_type}%"))

    # Region filter
    if context.preferred_regions:
        filters.append(Destination.region.in_(context.preferred_regions))

    # Travel style → budget tier
    if context.travel_style:
        tier_map = {"BUDGET": "BUDGET", "MID_RANGE": "MID_RANGE", "LUXURY": "LUXURY"}
        tier = tier_map.get(context.travel_style)
        if tier:
            filters.append(Destination.budget_tier == tier)

    if filters:
        query = query.where(and_(*filters))

    query = query.order_by(desc(Destination.avg_rating)).limit(limit)

    result = await db.execute(query)
    destinations = result.scalars().all()

    logger.info(
        "destination_search_complete",
        filters_applied=len(filters),
        results_found=len(destinations),
        budget_per_person=context.budget_per_person,
        regions=context.preferred_regions
    )

    return destinations


def build_destination_context(destinations: List[Destination]) -> str:
    """Build rich text context from destination data for Atlas's system prompt."""
    if not destinations:
        return "No matching destinations found in the database for the given criteria."

    context_parts = []

    for i, dest in enumerate(destinations, 1):
        highlights = dest.atlas_highlights or []
        cautions = dest.atlas_cautions or []
        tags = dest.highlight_tags or []

        if isinstance(highlights, str):
            try:
                import json
                highlights = json.loads(highlights)
            except Exception:
                highlights = [highlights]

        if isinstance(cautions, str):
            try:
                import json
                cautions = json.loads(cautions)
            except Exception:
                cautions = [cautions]

        budget_min = f"₹{dest.budget_per_person_min:,}" if dest.budget_per_person_min else "N/A"
        budget_max = f"₹{dest.budget_per_person_max:,}" if dest.budget_per_person_max else "N/A"

        part = f"""
--- Destination {i}: {dest.name} ---
ID: {dest.id}
Country: {dest.country} | Region: {dest.region}
Type: {dest.destination_type} ({dest.sub_type or 'N/A'})
Budget: {budget_min} – {budget_max} per person
Budget Tier: {dest.budget_tier or 'N/A'}

Best Time: {dest.best_months or 'N/A'}
Recommended Duration: {dest.duration_recommended or 'N/A'}
Visa for Indians: {dest.visa_info or 'N/A'}
Language: {dest.language or 'N/A'} | Currency: {dest.currency or 'N/A'}

Atlas's Pitch: {dest.atlas_pitch or 'N/A'}
Highlights: {', '.join(highlights) if highlights else 'N/A'}
Cautions: {', '.join(cautions) if cautions else 'N/A'}

Rating: {f"{dest.avg_rating:.1f}/5 ({dest.review_count} reviews)" if dest.avg_rating else "N/A"}
Tags: {', '.join(tags) if tags else 'N/A'}
"""
        context_parts.append(part)

    return "\n".join(context_parts)


def destination_to_card(dest: Destination) -> DestinationCardData:
    """Convert a Destination ORM object to DestinationCardData schema."""
    media_url = None
    for asset in dest.media_assets:
        if asset.asset_type == "PHOTO":
            media_url = asset.asset_url
            break

    tags = dest.highlight_tags
    if isinstance(tags, list):
        tags_list = tags
    elif isinstance(tags, dict):
        tags_list = list(tags.values()) if tags else []
    else:
        tags_list = []

    return DestinationCardData(
        id=str(dest.id),
        name=dest.name,
        country=dest.country,
        region=dest.region or "",
        destination_type=dest.destination_type or "",
        budget_per_person_min=dest.budget_per_person_min or 0,
        budget_per_person_max=dest.budget_per_person_max or 0,
        best_months=dest.best_months,
        duration_recommended=dest.duration_recommended,
        atlas_pitch=dest.atlas_pitch,
        atlas_highlights=dest.atlas_highlights,
        atlas_cautions=dest.atlas_cautions,
        avg_rating=dest.avg_rating,
        highlight_tags=tags_list,
        media_url=media_url,
        visa_info=dest.visa_info
    )


async def get_destination_cards(
    db: AsyncSession,
    destination_ids: List[str]
) -> List[DestinationCardData]:
    """Fetch destination cards by IDs."""
    valid_ids = [did for did in destination_ids if did]
    if not valid_ids:
        return []

    result = await db.execute(
        select(Destination)
        .options(
            selectinload(Destination.media_assets),
            selectinload(Destination.packages)
        )
        .where(Destination.id.in_(valid_ids))
    )
    destinations = result.scalars().all()
    return [destination_to_card(d) for d in destinations]
