"""
Trip bookings API — save and retrieve trip booking requests.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Column, String, Integer, Boolean, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from pydantic import BaseModel
from typing import Optional
import uuid

from app.core.database import get_db, Base
from app.core.logging import get_logger

router = APIRouter(prefix="/bookings", tags=["bookings"])
logger = get_logger(__name__)


class TripBookingRequest(BaseModel):
    destination_id: str
    destination_name: str
    session_key: str
    traveler_name: str
    phone: str
    travel_date: str
    num_travelers: int
    duration_days: int
    trip_purpose: Optional[str] = None
    notes: Optional[str] = None


class TripBooking(Base):
    __tablename__ = "trip_bookings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    destination_id = Column(String(50))
    destination_name = Column(String(255))
    session_key = Column(String(255))
    traveler_name = Column(String(255))
    phone = Column(String(50))
    travel_date = Column(String(50))
    num_travelers = Column(Integer)
    duration_days = Column(Integer)
    trip_purpose = Column(String(50), nullable=True)
    notes = Column(String(1000), nullable=True)
    status = Column(String(50), default="PENDING")
    created_at = Column(DateTime, server_default=func.now())


@router.post("/")
async def create_booking(request: TripBookingRequest, db: AsyncSession = Depends(get_db)):
    booking = TripBooking(
        destination_id=request.destination_id,
        destination_name=request.destination_name,
        session_key=request.session_key,
        traveler_name=request.traveler_name,
        phone=request.phone,
        travel_date=request.travel_date,
        num_travelers=request.num_travelers,
        duration_days=request.duration_days,
        trip_purpose=request.trip_purpose,
        notes=request.notes,
    )
    db.add(booking)
    await db.commit()
    await db.refresh(booking)

    logger.info(
        "booking_created",
        booking_id=str(booking.id),
        destination=request.destination_name,
        travelers=request.num_travelers
    )

    return {
        "booking_id": str(booking.id),
        "destination_name": booking.destination_name,
        "status": booking.status,
        "message": "Booking request received! Our team will reach out to confirm."
    }
