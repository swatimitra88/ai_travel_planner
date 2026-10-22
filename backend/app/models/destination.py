"""
Destination and related models for the travel planner database.
"""
from sqlalchemy import Column, String, Integer, BigInteger, Boolean, DateTime, Text, Float, ARRAY, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import uuid


class Destination(Base):
    __tablename__ = "destinations"

    id = Column(String(50), primary_key=True)
    name = Column(String(255), nullable=False)
    country = Column(String(100), nullable=False)
    region = Column(String(100))                # Southeast Asia, Europe, South Asia, etc.
    destination_type = Column(String(50))       # Beach, Mountain, City, Adventure, Cultural
    sub_type = Column(String(100))              # Hill station, Island, Backpacking hub, etc.

    # Budget (INR per person for standard 7-day trip)
    budget_per_person_min = Column(BigInteger)
    budget_per_person_max = Column(BigInteger)
    budget_tier = Column(String(20))            # BUDGET, MID_RANGE, LUXURY

    # Travel info
    best_months = Column(String(255))           # "Oct–Mar" or "Year-round"
    duration_recommended = Column(String(100))  # "7–10 days"
    visa_info = Column(String(255))             # "Visa-free for Indians", "e-Visa available"
    language = Column(String(100))
    currency = Column(String(50))

    # Atlas AI copy
    atlas_pitch = Column(Text)
    atlas_highlights = Column(JSONB)            # ["Pristine beaches", "Affordable food"]
    atlas_cautions = Column(JSONB)              # ["Monsoon Jul–Sep", "Crowded in peak season"]
    highlight_tags = Column(JSONB)              # ["Honeymoon", "Backpacker", "Family-friendly"]

    # Ratings
    avg_rating = Column(Float)
    review_count = Column(Integer, default=0)

    # Status
    listing_status = Column(String(20), default="LIVE")  # LIVE, HIDDEN

    media_assets = relationship("DestinationMedia", back_populates="destination",
                                cascade="all, delete-orphan")
    packages = relationship("TravelPackage", back_populates="destination",
                            cascade="all, delete-orphan")


class DestinationMedia(Base):
    __tablename__ = "destination_media"

    id = Column(String(50), primary_key=True)
    destination_id = Column(String(50), ForeignKey("destinations.id"), nullable=False)
    asset_type = Column(String(20))   # PHOTO, VIDEO
    asset_url = Column(Text)
    caption = Column(String(255))

    destination = relationship("Destination", back_populates="media_assets")


class TravelPackage(Base):
    __tablename__ = "travel_packages"

    id = Column(String(50), primary_key=True)
    destination_id = Column(String(50), ForeignKey("destinations.id"), nullable=False)
    package_name = Column(String(255))
    operator_name = Column(String(255))
    duration_days = Column(Integer)
    price_per_person = Column(BigInteger)
    includes = Column(JSONB)   # ["Flights", "Hotel", "Transfers"]
    package_type = Column(String(50))  # BUDGET, PREMIUM, LUXURY
    is_featured = Column(Boolean, default=False)

    destination = relationship("Destination", back_populates="packages")
