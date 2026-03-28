"""
Database setup script — creates tables and seeds sample destinations.
Run once: python scripts/setup_db.py
"""
import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.core.config import settings
from app.core.database import Base
from app.models.destination import Destination, DestinationMedia, TravelPackage
from app.models.user import AtlasUser, AtlasToken, AtlasSession, AtlasMessage
from app.api.bookings import TripBooking

SAMPLE_DESTINATIONS = [
    {
        "id": "dest-001",
        "name": "Bali",
        "country": "Indonesia",
        "region": "Southeast Asia",
        "destination_type": "Beach",
        "sub_type": "Island",
        "budget_per_person_min": 50000,
        "budget_per_person_max": 150000,
        "budget_tier": "MID_RANGE",
        "best_months": "Apr–Oct (dry season)",
        "duration_recommended": "7–10 days",
        "visa_info": "Visa on arrival for Indians (30 days, ~$35)",
        "language": "Bahasa Indonesian / English widely spoken",
        "currency": "IDR (₹1 ≈ 170 IDR)",
        "atlas_pitch": "Bali delivers everything — rice terraces, spiritual temples, beach clubs, and insane food for the price. It's endlessly Instagrammable but also genuinely beautiful.",
        "atlas_highlights": ["Legendary sunsets at Tanah Lot & Uluwatu", "Ubud for culture, Seminyak for parties, Canggu for vibes", "Affordable luxury — great resorts for ₹3–5k/night", "World-class surf and scuba"],
        "atlas_cautions": ["Avoid Jul–Aug if you hate crowds", "Traffic in Seminyak/Kuta can be brutal", "Touristy areas can feel overwhelming"],
        "highlight_tags": ["Honeymoon", "Backpacker", "Family-friendly", "Beach", "Cultural"],
        "avg_rating": 4.7,
        "review_count": 12400,
        "listing_status": "LIVE",
    },
    {
        "id": "dest-002",
        "name": "Thailand (Bangkok + Phuket)",
        "country": "Thailand",
        "region": "Southeast Asia",
        "destination_type": "Beach",
        "sub_type": "Island + City",
        "budget_per_person_min": 40000,
        "budget_per_person_max": 130000,
        "budget_tier": "BUDGET",
        "best_months": "Nov–Apr",
        "duration_recommended": "10–14 days",
        "visa_info": "Visa-free for Indians (30 days) — effective Nov 2024",
        "language": "Thai / English in tourist areas",
        "currency": "THB (₹1 ≈ 0.43 THB)",
        "atlas_pitch": "Thailand is the benchmark for budget travel in Asia — street food that'll blow your mind, beaches that look like screensavers, and a night market on every corner.",
        "atlas_highlights": ["Bangkok's food scene is unreal (₹100–200 per meal)", "Phi Phi and Krabi are postcard perfect", "Night markets, temples, and tuk-tuk chaos", "Extremely budget-friendly"],
        "atlas_cautions": ["Avoid May–Oct (heavy monsoon in south)", "Scams around major tourist sites", "Red light district areas in Bangkok can feel uncomfortable"],
        "highlight_tags": ["Backpacker", "Budget", "Foodie", "Beach", "Nightlife"],
        "avg_rating": 4.6,
        "review_count": 18700,
        "listing_status": "LIVE",
    },
    {
        "id": "dest-003",
        "name": "Manali + Spiti Valley",
        "country": "India",
        "region": "Domestic India",
        "destination_type": "Mountain",
        "sub_type": "Hill station + High altitude desert",
        "budget_per_person_min": 15000,
        "budget_per_person_max": 45000,
        "budget_tier": "BUDGET",
        "best_months": "Oct–Jun for Manali; Jun–Sep for Spiti",
        "duration_recommended": "10–15 days",
        "visa_info": "No visa needed — domestic",
        "language": "Hindi / English",
        "currency": "INR",
        "atlas_pitch": "If you want landscapes that look alien and sky so clear it feels fake — Spiti is it. One of India's most underrated adventures, and it won't break the bank.",
        "atlas_highlights": ["Key Monastery and Kibber village are otherworldly", "Road trip culture — bike or SUV both work", "Stargazing unlike anywhere else", "Photography paradise"],
        "atlas_cautions": ["Roads can be rough and altitude sickness is real — acclimatize properly", "Limited connectivity in Spiti", "Not great for elderly or young kids"],
        "highlight_tags": ["Adventure", "Road trip", "Photography", "Solo", "Friends"],
        "avg_rating": 4.8,
        "review_count": 6500,
        "listing_status": "LIVE",
    },
    {
        "id": "dest-004",
        "name": "Vietnam (Hanoi + Ha Long + Hoi An)",
        "country": "Vietnam",
        "region": "Southeast Asia",
        "destination_type": "Cultural",
        "sub_type": "Heritage + Nature",
        "budget_per_person_min": 45000,
        "budget_per_person_max": 120000,
        "budget_tier": "BUDGET",
        "best_months": "Feb–Apr (central & north)",
        "duration_recommended": "10–14 days",
        "visa_info": "e-Visa available for Indians (30 days, ~$25, single entry)",
        "language": "Vietnamese / English in tourist zones",
        "currency": "VND (₹1 ≈ 290 VND)",
        "atlas_pitch": "Vietnam is criminally underrated. Ha Long Bay on a boat, lantern-lit streets of Hoi An, pho at 6am — it's one of those places that gets under your skin.",
        "atlas_highlights": ["Ha Long Bay cruise is a bucket-list experience", "Hoi An is arguably the most beautiful town in Southeast Asia", "Street food is extraordinary and cheap", "Rich French colonial history"],
        "atlas_cautions": ["Weather varies a lot by region and month", "Long distances between north and south — budget for internal flights", "Motorbike traffic in Hanoi can be overwhelming"],
        "highlight_tags": ["Cultural", "Foodie", "Budget", "Honeymoon", "Photography"],
        "avg_rating": 4.7,
        "review_count": 9800,
        "listing_status": "LIVE",
    },
    {
        "id": "dest-005",
        "name": "Santorini + Athens",
        "country": "Greece",
        "region": "Europe",
        "destination_type": "Cultural",
        "sub_type": "Island + City",
        "budget_per_person_min": 150000,
        "budget_per_person_max": 400000,
        "budget_tier": "LUXURY",
        "best_months": "May–Jun, Sep–Oct",
        "duration_recommended": "10–12 days",
        "visa_info": "Schengen visa required for Indians (apply 3–4 weeks in advance)",
        "language": "Greek / English widely spoken",
        "currency": "EUR (₹1 ≈ 0.011 EUR)",
        "atlas_pitch": "Those iconic blue-domed churches and caldera sunsets aren't just photos — they're real. Greece hits different on honeymoons and milestone trips. Worth every rupee.",
        "atlas_highlights": ["Oia sunset is one of the world's best", "Athens and the Acropolis are genuinely moving", "Greek food is underrated", "Ferry hopping between islands is magical"],
        "atlas_cautions": ["Jul–Aug is peak — blazing hot, very crowded, very expensive", "Santorini specifically is pricey; mix in cheaper islands like Naxos or Paros", "Schengen visa process takes time — plan early"],
        "highlight_tags": ["Honeymoon", "Luxury", "Cultural", "Photography"],
        "avg_rating": 4.8,
        "review_count": 7200,
        "listing_status": "LIVE",
    },
    {
        "id": "dest-006",
        "name": "Rajasthan Circuit",
        "country": "India",
        "region": "Domestic India",
        "destination_type": "Cultural",
        "sub_type": "Heritage",
        "budget_per_person_min": 20000,
        "budget_per_person_max": 80000,
        "budget_tier": "MID_RANGE",
        "best_months": "Oct–Mar",
        "duration_recommended": "10–14 days",
        "visa_info": "No visa needed — domestic",
        "language": "Hindi / English",
        "currency": "INR",
        "atlas_pitch": "Rajasthan is India at its most epic — forts that glow gold at sunset, camel safaris into the Thar, and palaces that now serve as hotels. Deeply photogenic.",
        "atlas_highlights": ["Jaisalmer's golden fort and desert camps", "Udaipur is arguably India's most romantic city", "Palace hotels at surprisingly reasonable prices", "Vibrant local markets and textiles"],
        "atlas_cautions": ["Avoid Apr–Jun — extreme heat", "Touts and pushy vendors in tourist spots", "Long road distances between cities"],
        "highlight_tags": ["Cultural", "Heritage", "Honeymoon", "Family", "Photography"],
        "avg_rating": 4.6,
        "review_count": 8900,
        "listing_status": "LIVE",
    },
    {
        "id": "dest-007",
        "name": "Maldives",
        "country": "Maldives",
        "region": "South Asia",
        "destination_type": "Beach",
        "sub_type": "Island resort",
        "budget_per_person_min": 100000,
        "budget_per_person_max": 500000,
        "budget_tier": "LUXURY",
        "best_months": "Nov–Apr",
        "duration_recommended": "5–7 days",
        "visa_info": "Visa on arrival for Indians (30 days, free)",
        "language": "Dhivehi / English",
        "currency": "USD / MVR",
        "atlas_pitch": "The Maldives is the one splurge that delivers every single time. Overwater bungalows, glass-floor villas, underwater restaurants — it's not a place, it's an experience.",
        "atlas_highlights": ["Best snorkeling and diving in the world", "Private beach per villa at many resorts", "Sunset dolphin cruises are magical", "Absolutely zero crowds"],
        "atlas_cautions": ["Budget options are limited — guesthouse islands (Maafushi) exist but aren't the same", "Getting between atolls needs speedboats or seaplanes (extra cost)", "Very limited nightlife or cultural experiences"],
        "highlight_tags": ["Honeymoon", "Luxury", "Beach", "Diving"],
        "avg_rating": 4.9,
        "review_count": 5400,
        "listing_status": "LIVE",
    },
    {
        "id": "dest-008",
        "name": "Sri Lanka",
        "country": "Sri Lanka",
        "region": "South Asia",
        "destination_type": "Cultural",
        "sub_type": "Heritage + Beach + Wildlife",
        "budget_per_person_min": 30000,
        "budget_per_person_max": 100000,
        "budget_tier": "MID_RANGE",
        "best_months": "Dec–Mar (west/south coast)",
        "duration_recommended": "10–14 days",
        "visa_info": "ETA required for Indians (USD 20, apply online)",
        "language": "Sinhala / Tamil / English",
        "currency": "LKR (₹1 ≈ 3.7 LKR)",
        "atlas_pitch": "Sri Lanka packs a remarkable amount into a small island — ancient ruins, leopards in Yala, surf beaches, colonial charm, and some of the world's best cinnamon tea. All within 4 hours of India.",
        "atlas_highlights": ["Sigiriya Rock Fortress is a UNESCO gem", "Train journey through tea country is iconic", "Yala National Park for leopards", "Unawatuna and Mirissa beaches are gorgeous"],
        "atlas_cautions": ["Roads can be slow — budget extra travel time", "Some areas still rebuilding post-2022 economic crisis", "Avoid east coast May–Sep (monsoon)"],
        "highlight_tags": ["Cultural", "Wildlife", "Budget", "Honeymoon", "Family"],
        "avg_rating": 4.6,
        "review_count": 7600,
        "listing_status": "LIVE",
    },
]


async def seed_destinations(db: AsyncSession):
    for data in SAMPLE_DESTINATIONS:
        existing = await db.execute(
            __import__('sqlalchemy', fromlist=['select']).select(Destination).where(Destination.id == data["id"])
        )
        if existing.scalar_one_or_none():
            continue

        dest = Destination(**data)
        db.add(dest)

    await db.commit()
    print(f"✅ Seeded {len(SAMPLE_DESTINATIONS)} destinations")


async def main():
    engine = create_async_engine(settings.database_url, echo=True)
    session_factory = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    print("Creating tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Tables created")

    async with session_factory() as db:
        await seed_destinations(db)

    await engine.dispose()
    print("\n✅ Database setup complete!")
    print("   Run: ./start.sh to start the app")


if __name__ == "__main__":
    asyncio.run(main())
