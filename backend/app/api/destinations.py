"""
Destinations API — fetch destination cards and details.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import List
from pydantic import BaseModel

from app.core.database import get_db
from app.models.destination import Destination
from app.services.rag import destination_to_card
from app.schemas.chat import DestinationCardData

router = APIRouter(prefix="/destinations", tags=["destinations"])


class BatchRequest(BaseModel):
    ids: List[str]


@router.post("/batch")
async def get_destinations_batch(
    request: BatchRequest,
    db: AsyncSession = Depends(get_db)
):
    """Fetch multiple destination cards by ID."""
    if not request.ids:
        return {"cards": []}

    result = await db.execute(
        select(Destination)
        .options(
            selectinload(Destination.media_assets),
            selectinload(Destination.packages)
        )
        .where(Destination.id.in_(request.ids))
    )
    destinations = result.scalars().all()
    cards = [destination_to_card(d) for d in destinations]
    return {"cards": [c.model_dump() for c in cards]}


@router.get("/{destination_id}")
async def get_destination(destination_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Destination)
        .options(
            selectinload(Destination.media_assets),
            selectinload(Destination.packages)
        )
        .where(Destination.id == destination_id)
    )
    dest = result.scalar_one_or_none()
    if not dest:
        raise HTTPException(status_code=404, detail="Destination not found")
    return destination_to_card(dest).model_dump()
