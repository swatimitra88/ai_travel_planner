"""
Pydantic schemas for chat API request/response validation.
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum


class TripStage(str, Enum):
    EXPLORING = "EXPLORING"
    PLANNING = "PLANNING"
    SHORTLISTED = "SHORTLISTED"
    READY_TO_BOOK = "READY_TO_BOOK"


class ChatMessageRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: Optional[str] = Field(None, description="Existing session ID (null for new session)")

    class Config:
        json_schema_extra = {
            "example": {
                "message": "I want a beach holiday in Southeast Asia for 10 days under ₹1.5L per person",
                "session_id": None
            }
        }


class DestinationCardData(BaseModel):
    """Minimal destination data for inline chat card display."""
    id: str
    name: str
    country: str
    region: str
    destination_type: str          # Beach, Mountain, City, Cultural, Adventure
    budget_per_person_min: int
    budget_per_person_max: int
    best_months: Optional[str]
    duration_recommended: Optional[str]
    atlas_pitch: Optional[str]
    atlas_highlights: Optional[List[str]]
    atlas_cautions: Optional[List[str]]
    avg_rating: Optional[float]
    highlight_tags: Optional[List[str]] = []
    media_url: Optional[str] = None
    visa_info: Optional[str] = None


class BudgetBreakdownData(BaseModel):
    """Travel budget breakdown estimate."""
    total_budget: int
    num_travelers: int
    duration_days: int
    budget_per_person: int
    flight_estimate: int
    accommodation_estimate: int
    food_estimate: int
    activities_estimate: int
    misc_estimate: int
    is_feasible: bool
    notes: str


class StreamEventType(str, Enum):
    TEXT = "text"
    DESTINATION_CARDS = "destination_cards"
    QUICK_REPLIES = "quick_replies"
    BUDGET_BREAKDOWN = "budget_breakdown"
    TRIP_BOOKING = "trip_booking"
    SESSION_INIT = "session_init"
    DONE = "done"
    ERROR = "error"


class TripBookingData(BaseModel):
    destination_id: str
    destination_name: str


class StreamEvent(BaseModel):
    event: StreamEventType
    data: Any

    class Config:
        use_enum_values = True


class ChatHistoryItem(BaseModel):
    role: str
    content: str
    metadata: Optional[Dict[str, Any]] = None


class SessionContext(BaseModel):
    """User context gathered during conversation."""
    user_name: Optional[str] = None
    budget_total: Optional[int] = None          # Total trip budget in INR
    budget_per_person: Optional[int] = None
    num_travelers: Optional[int] = None
    duration_days: Optional[int] = None
    travel_style: Optional[str] = None          # BUDGET, MID_RANGE, LUXURY
    destination_type: Optional[str] = None      # Beach, Mountain, City, Adventure, Cultural
    preferred_regions: Optional[List[str]] = None
    travel_dates: Optional[str] = None          # e.g. "December", "Jan-Feb 2026"
    trip_purpose: Optional[str] = None          # HONEYMOON, FAMILY, SOLO, FRIENDS, CORPORATE
    visa_preference: Optional[str] = None       # VISA_FREE, ANY
    trip_stage: TripStage = TripStage.EXPLORING
