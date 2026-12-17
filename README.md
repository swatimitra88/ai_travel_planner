<p align="center">
  <img src="docs/hamsafar.svg" width="160" alt="Hamsafar, a warm terracotta orb with a friendly face" />
</p>

<h1 align="center">Hamsafar ✦</h1>

<p align="center">
  <b>Your AI travel companion: always by your side, wherever you wander.</b><br/>
  <i>Hamsafar (हमसफ़र) means "fellow traveler" in Hindi, Urdu and Persian.</i>
</p>

<p align="center">
  <img alt="status" src="https://img.shields.io/badge/status-early%20build-C17A5E" />
  <img alt="frontend" src="https://img.shields.io/badge/frontend-React%20%2B%20Vite-6BA8A4" />
  <img alt="backend" src="https://img.shields.io/badge/backend-FastAPI-6BA8A4" />
  <img alt="ai" src="https://img.shields.io/badge/AI-OpenAI-C4995A" />
  <img alt="built in public" src="https://img.shields.io/badge/built-in%20public-9B8EC4" />
</p>

---

Hamsafar is a travel planner you talk to like a well-travelled friend. Tell it where your heart is pulling you, and it works out the rest with you: where to go, when to go, what it'll really cost, what to watch out for, and how to get there.

There are no menus to dig through. Everything happens in one conversation, and the answers arrive as rich cards right in the chat.

> **You:** Bali in December, 2 of us, around ₹1.2L
>
> **Hamsafar:** ooh, you two are going to love this 💕 December's peak season but totally worth it. Here's my honest take: 3 nights in Seminyak for the beaches, then up to Ubud for rice terraces at sunrise. Skip the swing selfies 😉
>
> *[ Destination cards: Ubud · Seminyak · budget per person, best months, visa notes, highlights and cautions ]*

---

## At a glance

| | |
|---|---|
| **Who it's for** | South Asian travelers and the diaspora in the UK, UAE, US and Canada |
| **The problem** | Planning a trip means juggling many apps, AI planners can be confidently wrong, and few tools are built for Indian passports, rupee budgets or vegetarian and halal food |
| **The product** | One warm AI companion you chat with to dream, plan, book and share a trip |
| **Built so far** | A working chat planner that picks up trip details, searches destinations and streams replies with destination cards, budget breakdowns and trip requests, plus password-free sign-in |
| **Next** | The Hamsafar character with voice, day-by-day itineraries and booking in chat |
| **Read more** | [Product requirements (PRD)](PRD.md) · [User workflows](docs/WORKFLOWS.md) |

---

## A first look

<p align="center">
  <img src="docs/mockups.png" width="100%" alt="Three phone mockups of Hamsafar: a postcard-style welcome screen, a chat with a Kyoto destination card, and voice mode with a budget breakdown" />
</p>

<p align="center"><i>Design mockups of the planned Hamsafar experience: say hello, plan it in one chat, or just talk.<br/>The current build is an earlier, text-only version of the chat.</i></p>

---

## Why Hamsafar exists

Planning a trip today means juggling a pile of apps, and the AI tools that promise to help often get it wrong.

- **AI planners can be confidently wrong.** Closed restaurants, outdated visa rules and invented places mean travelers end up double-checking everything.
- **No single tool covers the whole journey.** One app for ideas, another for planning, another for bookings, and yet another during the trip.
- **Every session starts from zero.** No planner remembers that you're vegetarian, hate hostels, or went to Japan last year.
- **South Asian travelers are an afterthought.** Visa rules for Indian passports, budgets in rupees, vegetarian and halal food, multi-city family trips and WhatsApp-first habits are rarely designed for.

Hamsafar is built around these travelers from day one, and it's honest about what it doesn't know.

---

## Meet Hamsafar

> 🟠 **Coming soon.** The character below is designed but not built yet. Today you chat with Hamsafar by text; the face, moods and voice are next on the roadmap.

Hamsafar isn't a search box. It's one character with a face, a voice and a personality.

| | |
|---|---|
| **Look** | A warm terracotta orb with breathing pulse rings and eyes that blink |
| **Moods** | *happy* when idle · *hmm…* while thinking · *excited!* when it finds something great |
| **Voice** | It'll chat **and** speak. Tap the mic and just talk to it |
| **Tone** | Playful, warm, honest. Reacts like a friend first, then gives you the practical details |

A few things Hamsafar says:
- *"psst — where's your heart pulling you? 🌍"*
- *"spill the dream… I'll make it real ✨"*
- *"my honest take: go for sunrise at Tegallalang, skip the swing selfies 😉"*

Behind that one friendly face, separate specialist agents take care of planning, budgets, bookings, live trip help and sharing. You only ever talk to Hamsafar.

---

## What it does

### Working today
| Feature | What you get |
|---|---|
| 💬 **Chat to plan** | Describe your trip in your own words. Hamsafar asks a few friendly follow-ups (budget, who's going, how long, what vibe) |
| 🗺️ **Destination cards** | Budget per person, best months, recommended length, visa notes for Indian travelers, highlights and honest cautions, all inline in the chat |
| 💰 **Budget breakdown** | Ask what it'll cost and get flights, stays, food and activities split out, with an honest "does this fit?" check |
| 🧠 **Remembers the conversation** | Your budget, travelers, dates and style carry through the chat, so you never repeat yourself |
| ⚡ **Quick replies** | One-tap suggestions to keep the conversation moving |
| 📝 **Save a trip request** | Pick a destination and send a trip request with your dates and group size |
| 🔐 **Password-free login** | Sign in with a one-time code by phone or email. Sending the code by SMS or email comes next; in development it shows on screen |

### On the roadmap
| Feature | What it'll do |
|---|---|
| 🟠 **The Hamsafar character** | The animated, voice-enabled companion described above |
| 📅 **Day-by-day itineraries** | A full plan you can tweak, with a live budget tracker |
| ✈️ **Booking** | Flights and hotels without leaving the chat |
| 🎧 **Audio guides** | Hamsafar narrates each place as you walk through it |
| 🌿 **Go Local mode** | Hidden gems at local prices instead of tourist traps |
| ✅ **Verified info** | Badges showing when a recommendation was last checked |
| 🧭 **Live trip companion** | Flight and gate alerts, closures and instant re-planning mid-trip |
| 🐦 **Find your hamsafar** | Match with solo travelers going to the same place at the same time |
| 📸 **Share your trip** | AI-written captions and reviews, and friends can copy your itinerary |
| 🏆 **Travel badges** | Achievements like *Golden Hour Hunter* and *Street Food Legend* |

The full product plan, screens and edge cases are in **[PRD.md](PRD.md)**.

---

## How it works

```mermaid
flowchart LR
    U([You]) -->|message| FE[React chat app]
    FE -->|streams back| U
    FE -->|POST /chat/message| API[FastAPI backend]
    API --> CX[Context extractor<br/>budget, travelers, dates, style]
    CX --> DB[(PostgreSQL<br/>destinations, sessions)]
    DB --> RAG[Destination search]
    RAG --> AI[Hamsafar AI<br/>OpenAI]
    AI -->|text, cards, quick replies| API
    API -->|server-sent events| FE
```

1. **Understand.** Each message is read for trip details like budget, number of travelers, length, dates and style, then merged into your session.
2. **Search.** Matching destinations are pulled from the database using those details.
3. **Respond.** The AI writes a reply in Hamsafar's voice, grounded in that destination data rather than made up.
4. **Stream.** Text, destination cards, quick replies and budget breakdowns stream into the chat as they're ready.

Step-by-step user journeys, including sign-in, planning and trip requests, are in **[docs/WORKFLOWS.md](docs/WORKFLOWS.md)**.

### Where it's heading: one face, many agents

```mermaid
flowchart TB
    U([You]) <--> H((Hamsafar))
    H --- P[Planner agent<br/>itineraries]
    H --- B[Budget agent<br/>costs and deals]
    H --- K[Booking agent<br/>flights and hotels]
    H --- C[Companion agent<br/>live trip help]
    H --- S[Social agent<br/>captions and reviews]
```

---

## Design

Warm, calm and human, never transactional.

| Colour | Hex | Used for |
|---|---|---|
| 🟤 Terracotta | `#C17A5E` | Hamsafar, buttons, your chat bubbles |
| 🟢 Teal | `#6BA8A4` | Go Local, community |
| 🟡 Amber | `#C4995A` | Budget, tips |
| 🟣 Lavender | `#9B8EC4` | Badges, achievements |
| ⚪ Warm off-white | `#F8F6F3` | Background |

---

## Project structure

```
backend/
  app/
    api/          chat, auth, destinations and bookings endpoints
    services/     AI responses, context extraction, destination search, budget
    models/       database tables
    schemas/      request and response shapes
  scripts/        database setup with sample destinations
frontend/
  src/
    components/   chat window, message bubbles, destination cards, login
    hooks/        chat and auth state
docs/             user workflows and images for this README
PRD.md            full product requirements
start.sh          starts backend and frontend together
```

---

## Run it locally

**You'll need:** Python 3.11+, Node 18+, PostgreSQL, and an OpenAI API key.

1. **Configure the backend**
   ```bash
   cp backend/.env.example backend/.env
   ```
   Then fill in your own values in `backend/.env`. That file is git-ignored, so never commit it.

2. **Create the database and sample destinations**
   ```bash
   cd backend
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   .venv/bin/python scripts/setup_db.py
   cd ..
   ```

3. **Start both servers**
   ```bash
   ./start.sh
   ```
   The backend runs on `http://localhost:8000` and the app on `http://localhost:5175`.

### Environment variables

Set these in `backend/.env`. The required ones have no default.

| Variable | Required | What it is |
|----------|----------|-----------|
| `OPENAI_API_KEY` | Yes | Your OpenAI API key |
| `DATABASE_URL` | Yes | PostgreSQL connection string (`postgresql+asyncpg://…`) |
| `SECRET_KEY` | Yes in production | A long random string |
| `APP_ENV` | No | `development` or `production`. Login codes are only shown on screen in development |
| `OPENAI_MODEL` | No | Defaults to `gpt-4o` |
| `CORS_ORIGINS` | No | Comma-separated origins allowed to call the API |
| `OPENAI_MAX_TOKENS`, `OPENAI_TEMPERATURE` | No | Response length and creativity |
| `DATABASE_POOL_SIZE`, `DATABASE_MAX_OVERFLOW` | No | Database connection pool |
| `LOG_LEVEL`, `LOG_FORMAT` | No | Logging |
| `SESSION_TTL_HOURS`, `MAX_SESSION_HISTORY` | No | How long chats are kept and how much history is sent to the AI |

---

## Status

Hamsafar is an early build, developed in public. The chat planner works end to end with a starter set of destinations, and the character, itineraries and booking are next.

Hamsafar's working name was **Atlas**, so the current screens and parts of the code still use that name. Rebranding the app to Hamsafar is part of the next build.

<p align="center"><i>Your trip. Your way. Your hamsafar. ✦</i></p>
