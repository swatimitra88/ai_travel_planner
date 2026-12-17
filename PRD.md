# Hamsafar — Product Requirements Document (PRD)
**Version:** 2.1  
**Last updated:** December 2026  
**Status:** Draft (living document)

---

## 1. Problem Statement

Travel planning in 2026 is broken in three ways:

**Problem 1 — AI tools lie confidently.**  
In our review of public feedback on AI travel planners (Reddit, App Store, Product Hunt, Trustpilot), wrong facts were the most common complaint — closed restaurants, wrong opening hours, invented attractions, outdated visa rules. Users cannot trust AI outputs, so they double-check every suggestion by hand. One wrong recommendation can ruin a day or strand a traveler.

**Problem 2 — No single tool covers the full journey.**  
The most common advice on r/travel is to use two apps: Wanderlog for planning, TripIt for tracking bookings. Planners can't book. Bookers can't plan. Users juggle 4–5 apps for one trip — the handoff between inspiration → itinerary → booking → in-destination is completely broken.

**Problem 3 — Every AI planner starts from zero.**  
No tool remembers that you hate hostels, prefer window seats, are vegetarian, hold an OCI card, or visited Japan last year. Every session is a blank slate. Recommendations remain generic rather than personal.

**Compounding problem — South Asian and diaspora travelers are ignored.**  
Close to 2 billion people live in India, Pakistan, Bangladesh and Sri Lanka, with large diaspora communities in the UK, UAE, USA and Canada, yet almost no AI travel tools are built for their context: visa complexity for Indian passport holders, multi-city family travel, budget-consciousness, vegetarian dietary needs, halal food requirements, and WhatsApp-native communication patterns.

---

## 2. Product Vision

**Hamsafar** (Urdu/Hindi/Persian for "fellow traveler") is a conversational AI travel advisor that feels like texting a knowledgeable friend — not navigating a travel app. Everything surfaces inside a single chat as rich inline cards: maps, day plans, restaurant recommendations, audio guides, budget breakdowns. There are no separate screens to navigate to.

> "Your trip. Your way. Your hamsafar."

Hamsafar is the first AI travel planner that is:
- **Conversational** — everything happens in chat; the AI avatar narrates, recommends, and adjusts in natural language
- **Trustworthy** — every recommendation is verified; uncertainty is stated honestly
- **Persistent** — remembers who you are across every trip
- **End-to-end** — inspiration → plan → booking → in-destination, in one app
- **Culturally grounded** — built for South Asian and diaspora travelers from day one

### Design Inspirations Synthesized
| Source | Feature Adopted |
|--------|----------------|
| CYA On The Road | Audio narration per place — Hamsafar speaks as you walk |
| Travellers / Travello | Community layer — tips from real South Asian travelers |
| Wayyes | Visual photo-route timeline — journey as a flowing city spine |
| Spot Hunter | Photo spot guide — best angle, golden hour time, crowd level |
| Popsicle | Go Local mode — hidden gems at local prices, tourist ↔ local toggle |
| Oloha | Gamification — achievement badges, XP bar, travel personality unlocks |
| Parindey | Travel partner matching — find your hamsafar for solo travelers |

---

## 3. Design System

### Color Palette
| Token | Value | Usage |
|-------|-------|-------|
| `--primary` | `#C17A5E` | CTAs, active states, AI avatar ring |
| `--primary-light` | `#F5EAE6` | Pastel card fills, soft highlights |
| `--teal` | `#6BA8A4` | Go Local mode, community, teal accents |
| `--teal-light` | `#E8F2F1` | Seafoam card fills |
| `--amber` | `#C4995A` | Budget, photo spot guides, warnings |
| `--amber-light` | `#F5EDD8` | Parchment tip cards, amber fills |
| `--lavender` | `#9B8EC4` | Badges, Osaka route node, achievements |
| `--lavender-light` | `#EEEBF7` | Lavender card fills |
| `--bg` | `#F8F6F3` | App background — warm off-white |
| `--card` | `#FFFFFF` | Card background |
| `--border` | `#EDE9E4` | Card borders, dividers |
| `--text` | `#252320` | Primary text — near-black warm |
| `--text-muted` | `#9A9590` | Secondary labels, timestamps |
| `--success` | `#7BBB9A` | Online status, live trip indicators |

### Typography
- Headings: System UI, 600 weight
- Body: System UI, regular
- Labels / chips: 7.5–8.5px, uppercase with letter-spacing for section headers
- No decorative fonts — clean, legible on small screens

### Component Language
- Corners: 12–14px radius on cards, 20px on chips and input bars, 38px on phone frame
- Shadows: `0 2px 10px rgba(0,0,0,0.04)` on cards — subtle, not deep
- Avatar: 🧳 emoji in `--primary` gradient circle, green online dot at bottom-right
- AI bubbles: white card `border-radius: 3px 14px 14px 14px`
- User bubbles: `--primary` fill, `border-radius: 14px 3px 14px 14px`

---

## 4. Goals and Success Metrics

### Business Goals
- Generate users and traction to support a Substack/Medium live-coding narrative
- Demonstrate technical differentiation in conversational AI travel planning

### Success Metrics (MVP — 90 days post launch)
| Metric | Target |
|--------|--------|
| Itinerary completions | > 60% of sessions |
| Trust score (user rates plan as believable) | > 4.2 / 5 |
| Return sessions (user creates 2+ trips) | > 30% |
| Time to first itinerary | < 3 minutes |
| Verified data coverage | > 85% of recommendations |
| Audio guide plays per trip | > 2 per active user |
| Go Local mode activations | > 25% of trips |
| Badge unlocks (engagement signal) | > 1 per completed trip |

---

## 5. User Personas

### Persona 1 — Priya, 31, London (Primary)
Indian diaspora, works in tech, travels 3–4 times/year. Holds Indian passport — visa complexity is real. Vegetarian. Books 6–8 weeks in advance. Frustrated that every AI planner assumes she doesn't need a visa. Wants one app that knows her. Will love Go Local mode and audio guides.

### Persona 2 — Arjun, 27, Bangalore (Primary)
First-time international traveler. Budget-conscious ($800 total). Overwhelmed by planning. Has tried ChatGPT but got wrong visa information. Needs guardrails, honest guidance, and a budget tracker he can trust. Will respond to the Badges system.

### Persona 3 — Meera & Rohan, 35+38, Mumbai (Secondary)
Couple planning annual international trip. Meera wants culture, Rohan wants food. Currently plan on a shared Google Sheet. Want an app that handles compromise for them.

### Persona 4 — Aisha, 24, Dubai (Secondary)
Solo South Asian female traveler. Needs halal food filters, safe solo travel tips, and travel partner matching. Travel partner matching is a primary draw.

### Persona 5 — Tech-savvy global traveler, 28–40 (Secondary)
Uses Wanderlog today but frustrated by the 5-message AI cap and no booking integration. Will switch to any tool with a better end-to-end experience. Not brand-loyal.

---

## 6. User Stories

### Must Have (MVP)
- As a user, I want to describe my trip conversationally and get a full plan in under 3 minutes
- As a user, I want Hamsafar to narrate each place with audio as I walk through it
- As a user, I want to see which recommendations have been recently verified
- As a user, I want the app to remember my dietary restrictions, travel style, and past destinations
- As a user, I want a running budget estimate as my itinerary is built
- As a user, I want to switch to Go Local mode for hidden gems at local prices
- As a user, I want to earn badges for travel achievements that reflect my style
- As a user, I want the app to alert me to changes (closures, delays) and replan in real time
- As a user, I want to find other South Asian solo travelers going to the same destination

### Should Have (v1.1)
- As a user, I want to book flights and hotels without leaving the app
- As a group, we want to each enter preferences and have Hamsafar build a plan for everyone
- As an Indian passport holder, I want automatic visa requirement checks

### Could Have (v2.0)
- As a traveler with mobility limitations, I want accessibility mode filtering
- As a user, I want WhatsApp integration for itinerary sharing

---

## 7. Functional Requirements by Screen

---

### Screen 1 — Splash / Onboarding

**Purpose:** Convert a curious visitor into an active planner or returning user within 60 seconds. Establish Hamsafar as an AI travel advisor, not a navigation app. Carousel communicates value; auth section handles both new and returning users.

---

#### 1a — Carousel (3 slides, auto-advance every 3.2s, swipe-enabled)

**Slide 1 — Brand / Hero**
- 🧳 avatar: `--primary` gradient circle, pulsing glow ring, green online dot
- Label: "Your personal travel advisor" (uppercase, muted)
- Title: "Hamsafar ✦"
- Subtitle: "हमसफ़र · 'fellow traveler' · I plan. You explore. Together."
- Feature tiles (3): "💬 Talk to plan", "✓ Verified data", "🎧 Audio guides"
- AI intro bubble: "Hey! 👋 I'm Hamsafar — your AI travel companion..."

**Slide 2 — Audio + Go Local**
- 🎧 avatar: `--teal` gradient circle
- Title: "Your guide in your ear 🎙️"
- Sub: "Hamsafar narrates every place as you walk — local secrets, hidden stories, perfect photo spots."
- Feature tiles: "🌿 Go Local mode", "📸 Photo spots", "⭐ Hidden gems"
- Teal AI bubble with audio transcript preview

**Slide 3 — Partner Matching / South Asian Positioning**
- 🐦 avatar: `--amber` gradient circle
- Title: "Find your Hamsafar 🌏"
- Sub: "Match with South Asian solo travelers heading to the same place at the same time."
- Feature tiles: "🇮🇳 Diaspora-first", "🏆 Travel XP", "💰 Live budget"
- Parchment AI bubble showing a sample partner match teaser

**Carousel Behavior:**
- Dot indicator: active dot expands to pill shape in `--primary`, inactive dots in `--border`
- Auto-advances; pauses on user interaction for 5 seconds then resumes
- Swipe gesture supported (touch + mouse drag)

---

#### 1b — Auth Section (below carousel, always visible)

**Primary CTA:** "✦ Start planning — it's free"
- Full-width, `--primary` fill, rounded 13px, shadow
- Launches guest session → chat screen, no account required

**Social Auth Row:**
- "or sign in with" divider
- Three buttons: Google · Apple · Facebook (OAuth)
- Each shows provider icon + label

**Email Login:**
- "🔑 Log in with email" secondary button
- White fill, `--border` border

**Returning User:**
- "Already have an account? Sign in →" ghost text below
- `--primary` colored link

**Guest Session:**
- Tapping "Start planning" creates an anonymous session
- First save/export prompts account creation
- Guest sessions preserved for 7 days; claimed on sign-up

---

**Acceptance Criteria:**
- [ ] Carousel auto-advances every 3.2s; pauses on interaction
- [ ] Dot indicator updates in sync with slide
- [ ] Swipe gesture works on mobile (min 40px drag threshold)
- [ ] "Start planning" launches guest chat session — no auth required
- [ ] Google + Apple OAuth complete in under 5 seconds
- [ ] Email sign-up flow: email → OTP or magic link (no password required at MVP)
- [ ] Guest session data (trip in progress) is preserved and transferred on account creation
- [ ] Auth section visible without scrolling on 375px viewport
- [ ] Splash renders in under 1 second on 4G
- [ ] Carousel slides render at correct aspect ratio on all screen sizes (320px–430px width)

---

### Screen 2 — Chat (Core Screen)

**Purpose:** The primary interface. Everything happens here. Hamsafar surfaces rich inline cards (map card, day card, restaurant card, audio player, budget snapshot) as responses — there are no separate screens to navigate to.

**AI Avatar (persistent top bar):**
- 🧳 avatar with `--primary` gradient, green online dot
- Name: "Hamsafar" in bold
- Status line: "● Online" in `--success` green
- Options menu (⋯) top right

**Conversation Flow:**
- AI opens with an open question ("Where's your heart pulling you?")
- AI asks qualifying questions conversationally (style, duration, budget, pace)
- User responses are bubbles in `--primary` fill
- AI responses are white card bubbles with 3px left corner
- After intake, AI builds and surfaces inline rich cards

**Quick Chips (above input bar):**
- "🌅 Free afternoon", "💸 Cheaper", "🗺 Map", "🌿 Go local"
- Chips in `--primary` fill (active) or white + border (inactive)
- Tap a chip to send that modification request instantly

**Input Bar:**
- Rounded input box with "Talk to Hamsafar..." placeholder
- 🎤 microphone button in `--primary` fill with shadow
- Voice mode: input bar turns blush `#F5EAE6` with pulsing dot

**Rich Inline Cards (served in chat):**
- Day plan card (collapsible day-by-day list)
- Map card (Mapbox embed with color-coded pins)
- Place card (see Screen 4)
- Audio player card (see Screen 5)
- Budget snapshot card
- Community tip card (from South Asian travelers in-destination)

**Acceptance Criteria:**
- [ ] First AI response appears within 3 seconds of user input
- [ ] AI asks 3–5 qualifying questions before generating plan
- [ ] Rich inline cards render within 2 seconds of AI mention
- [ ] Quick chips send modification request in one tap
- [ ] Voice input transcribes in real time
- [ ] Chat history persists across sessions (logged-in users)
- [ ] AI never references app menus or navigation — all actions happen in chat

---

### Screen 3 — Route Timeline

**Purpose:** Visual overview of the full trip as a flowing city spine. Inspired by Wayyes. Allows at-a-glance understanding of the journey structure and per-city photo strips.

**Visual Design:**
- Vertical timeline with route spine (gradient: `--primary` → `--amber` → `--teal` → `--lavender`, 25% opacity)
- Each city node: filled circle in its city color, white border, colored box-shadow
- City name + date range header
- Photo strip: 3 horizontal pastel tiles (emoji placeholders → real photos from community/API)
- "Listen" button per city in city accent color
- Cost and place count per city
- "Plan [City]" placeholder card (dashed border) for unplanned cities

**City Node States:**
- Active: filled circle, full opacity content
- Upcoming unplanned: faded (0.45 opacity), dashed placeholder card
- Completed (during live trip): checkmark overlay

**Acceptance Criteria:**
- [ ] Timeline renders all cities in order top to bottom
- [ ] Photo strip shows minimum 3 tiles per planned city
- [ ] Route spine connects all city nodes with smooth gradient
- [ ] Tap on city tile opens chat context for that city
- [ ] "Listen" button triggers audio narration for that city (see Screen 5)
- [ ] Unplanned cities show a prompt card that opens chat on tap

---

### Screen 4 — Place Card (Photo Spot Mode)

**Purpose:** Detailed view for a specific place. Surfaced inline in chat when Hamsafar mentions a spot. Includes Spot Hunter photo guide layer.

**Hero Section:**
- Gradient header (pastel blend: `--primary-light` → `--amber-light`, no dark overlays)
- Large emoji placeholder (→ real photo at scale)
- Place name + verification badge
- Traveler avatar stack (recent visitors from community)
- "Photo Spot" badge top right in `--amber` when applicable

**Photo Shot Guide (Spot Hunter layer):**
- 4-tile grid: Compass angle, Golden hour time, Blue hour time, Crowd level at best time
- Tiles use `--bg` or pastel fills with category color accent
- Shown only when photo spot data is available

**Hamsafar Tip Card:**
- Parchment card (`#F5EDD8`, `--amber-light` border)
- 🧳 avatar inline
- Italic narration of a local secret or specific shot advice

**Action Buttons:**
- Primary: "📍 Take me there" → opens directions in-chat
- Secondary: "📸 Save spot" → adds to photo spots collection

**Acceptance Criteria:**
- [ ] Place card opens inline in chat (not as a separate screen)
- [ ] Verification badge shows data source and last-checked date
- [ ] Photo shot guide appears only for places with photo spot data
- [ ] Golden hour and blue hour times are calculated for the destination's latitude/longitude and trip dates
- [ ] Crowd level data sourced from Google Popular Times or equivalent
- [ ] "Take me there" works offline (cached map tile)

---

### Screen 5 — Audio Narration

**Purpose:** Hamsafar narrates each place as a voice message, surfaced in chat. Inspired by CYA On The Road. Makes sightseeing feel like having a guide in your ear.

**Audio Player Card (inline in chat):**
- ▶ Play button in `--primary` fill with shadow
- Track title: "Hamsafar narrates"
- Subtitle: duration, place name, content category ("Local secrets")
- Waveform visualization: 6 bars, active bars in `--primary`, inactive in `--border`
- Progress bar: thin, `--primary` fill at 75% opacity
- Transcript preview (italic, 1–2 lines)
- Generated via ElevenLabs TTS at runtime, cached after first play

**Listening State (input bar):**
- Input bar turns blush (`#F5EAE6`)
- Pulsing dot in `--primary`
- "Listening..." placeholder text
- Microphone button remains active for voice interruption

**Content Types (audio narration categories):**
- Local secrets ("3 things no guidebook mentions")
- Historical context ("Built in 645 AD...")
- Food guide ("89 stalls on this street, the one to try is...")
- Photo tips ("Stand slightly left of centre, shoot upward")

**Acceptance Criteria:**
- [ ] Audio card surfaces in chat when user is near a place (geofence trigger or manual tap)
- [ ] Audio generated on-demand using ElevenLabs API
- [ ] Audio cached locally after first play — works offline
- [ ] Transcription visible below player (accessibility)
- [ ] "Listening" state activates when audio plays
- [ ] User can interrupt audio with a voice command or text
- [ ] Audio duration shown before play (not just after)

---

### Screen 6 — Go Local Mode

**Purpose:** Switch from tourist-track recommendations to hidden gems at local prices. Toggle on/off from chat or quick chip.

**Toggle:**
- Tourist | Local pill toggle in top bar
- "Local 🌿" active state in `--teal` fill
- "Go Local on 🌿" message from Hamsafar when activated

**Hidden Gem Cards:**
- White card with `--teal` left border
- Pastel header tile (seafoam or parchment gradient, emoji placeholder → real photo)
- "HIDDEN GEM" badge in `--teal` fill, top-left of image
- Place name, age/context description, price in local currency + USD
- Category tags in `--teal-light` fill

**Hamsafar framing message:**
- Explains Go Local is for places that "won't appear on TripAdvisor"
- Sets expectation: local prices, authentic experience

**Action Buttons:**
- "✅ Go fully local" → replaces all tourist recommendations with Go Local equivalents
- "Mix it" → blends both categories (default)

**Acceptance Criteria:**
- [ ] Toggle visible from chat quick chips and from within route view
- [ ] Go Local places sourced from community contributions + curated dataset for South Asian cities
- [ ] "HIDDEN GEM" badge appears only on verified local-only spots
- [ ] Price shown in both local currency and USD/GBP
- [ ] "Go fully local" mode re-runs itinerary with all local alternatives
- [ ] Toggle state persists within session; user can switch back at any time

---

### Screen 7 — Find Your Hamsafar (Partner Matching)

**Purpose:** Match solo travelers heading to the same destination at the same time. Built specifically for South Asian solo travelers who want a hamsafar (fellow traveler), not just a travel buddy app.

**Header:**
- "Find your Hamsafar 🐦" title
- Active filter chip: city + month (e.g. "Tokyo · Apr")

**Traveler Cards:**
- Avatar: flag emoji of nationality, gradient background in persona color
- Name, age, city of origin
- City badge (origin) in `--primary-light`
- Travel dates, trip style tags (Solo, Foodie, Photography, etc.)
- Interest chips: white + border for soft tags
- Match score: circular badge, number + "match" label in city's accent color
- Hamsafar Overlap Card: parchment card showing shared itinerary moments ("Both visiting Asakusa + Tsukiji on Day 3 🎉")
- Actions: "👋 Say hello" (primary CTA) + "👀 View trip" (secondary)

**Safety Features:**
- Verified profiles only (phone or social auth)
- In-app messaging only — no external contact sharing until both parties agree
- Report / block available on every card

**Acceptance Criteria:**
- [ ] Matching shows travelers within ±3 days of user's dates
- [ ] Match score calculated from: overlapping interests, pace compatibility, dietary match, shared planned places
- [ ] Hamsafar overlap card appears only when ≥2 itinerary places overlap
- [ ] "Say hello" opens in-app chat — no external links
- [ ] Profiles show community verification status
- [ ] Filter by: gender, nationality, travel style, specific city within destination

---

### Screen 8 — Achievements & Badges

**Purpose:** Gamification layer that rewards travel behaviors and reveals the user's travel personality. Makes Hamsafar sticky beyond individual trips.

**Achievement Header:**
- Unlocked badge display: large icon in rounded square, `--primary` gradient background
- Achievement name + description
- XP progress bar (e.g. "Explorer · 650 / 1000 XP")

**Badge Grid (All Badges):**
- White card per badge, 40px rounded icon tile in pastel fill
- Badge name + unlock condition
- State:
  - Unlocked: "Done ✓" chip in `--teal-light` fill
  - In progress: "X/N" chip in `--border` fill
  - Locked: "Locked" chip in `--border` fill, card at 0.5 opacity

**Travel Personality System:**
- Personality unlocked after 5 badges (e.g. "Sakura Chaser", "Street Food Legend", "Golden Hour Hunter")
- Personality shown on partner matching card

**Hamsafar Nudge Card:**
- Parchment card at bottom of badge list
- Suggests the next action to unlock nearest badge

**Badge Catalogue (MVP set):**
| Badge | Icon | Unlock Condition |
|-------|------|-----------------|
| Sakura Chaser 🌸 | 🌸 | Visit a destination during its bloom/festival season |
| Golden Hour Hunter | 📸 | Visit 3 photo spots at golden hour |
| Street Food Legend | 🍜 | Try 10+ street food dishes (via Go Local) |
| Night Owl | 🌙 | Visit a night market after midnight |
| Hidden Gem Finder | 🕌 | Visit 5 Go Local places on one trip |
| Audio Addict | 🎧 | Play audio guides for 10+ places |
| Hamsafar Found | 🐦 | Connect with and travel alongside a partner match |
| Budget Boss | 💰 | Complete a trip under budget by 10%+ |

**Acceptance Criteria:**
- [ ] Badge unlocks trigger in real time (during live trip via location / itinerary completion)
- [ ] XP accumulates across all trips (persistent, not per-trip)
- [ ] Achievement header animates on unlock (pop-in animation)
- [ ] Personality unlocks after threshold badges, appears on user profile
- [ ] Nudge card updates to next closest unlockable badge
- [ ] Badges visible on partner matching profile card

---

### Screen 9 — Budget Tracker

**Purpose:** Show the real cost of the trip in real time as it's built. Live budget bar prevents sticker shock at booking.

**Hero Budget Bar:**
- Gradient header in `--primary` → `--amber` (muted terracotta gradient)
- Total amount spent vs. budget (e.g. "$1,780 of $2,000")
- Progress bar: white fill at 85% opacity on gradient bg
- "89% used" + "XX left" text

**Category Breakdown (white card):**
- Per-category rows: emoji icon + category name + amount
- Thin progress bar per category in category color (75% opacity)
- Categories: ✈️ Flights, 🏨 Hotels, 🍜 Food, 🎟 Activities

**AI Tip Card:**
- Parchment card with 💡 icon
- Specific suggestion: "Swap 1 hotel night → Airbnb · Save ~$80 · still 4⭐"

**CTA:**
- "💸 Make it cheaper" → sends optimization request to Hamsafar in chat

**Acceptance Criteria:**
- [ ] Budget total updates within 3 seconds of any itinerary change
- [ ] Flight and hotel prices are live (not cached >24 hours)
- [ ] Over-budget alert fires at >10% over budget
- [ ] "Make it cheaper" reduces estimated cost by >15% in AI response
- [ ] Currency conversion is accurate to same-day rate
- [ ] Budget tracker accessible inline in chat as a card (not only as a separate screen)

---

### Screen 10 — Live Trip (Trip Companion Mode)

**Purpose:** Switch from planning to real-time travel assistant. Activates automatically on day of first flight or via manual "Start trip." Hamsafar stays with you through the entire journey.

**Top Bar:**
- Hamsafar avatar with "With you in [City] 🌸" status
- "Trip live" pill: green pulsing dot + "Trip live" text

**Proactive Alert System:**
- Hamsafar sends a chat bubble alert for: early closures, flight delays, weather changes
- Alert bubble uses warm blush card (`#FDF0EC`, `#E8CBBE` border) — not red, not alarming
- Inline action buttons: primary (accept change) + secondary (see alternatives)

**Status Tiles (3-column grid):**
- Weather: condition icon + temperature
- Flight: flight number + "On time" / delay in `--success`
- Offline: cache indicator in `--success`
- Tiles in white card with `--border`

**Offline Mode:**
- Full itinerary cached when "Start trip" is activated
- Offline indicator shows "Cached" status in green
- Audio narrations pre-downloaded

**Acceptance Criteria:**
- [ ] Full itinerary accessible offline (cached on trip start)
- [ ] Flight delay alert fires within 5 minutes of airline update (AviationStack API)
- [ ] Closure alert fired when venue hours change same day (Google Places webhook)
- [ ] Alternative suggestion offered within 30 seconds of closure alert
- [ ] Re-planned itinerary generated in under 60 seconds
- [ ] Emergency info (local numbers, embassy, nearest hospital) available offline
- [ ] Battery-efficient: no continuous GPS polling; geofence triggers only

---

## 8. Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| Page load time | < 2s on 4G |
| AI first response | < 3s (streaming output) |
| Full itinerary generation | < 30s |
| Audio narration generation | < 5s per place |
| Map render | < 1s |
| Offline access | Full itinerary + audio cached on trip start |
| Uptime | 99.5% |
| Data encryption | AES-256 at rest, TLS 1.3 in transit |
| GDPR compliance | Full (EU users) |
| Mobile responsiveness | iOS + Android web + PWA |
| Accessibility | WCAG 2.1 AA |

---

## 9. Tech Stack

| Layer | Technology | Status |
|-------|-----------|--------|
| Frontend | React + Vite | ✅ In use · installable PWA planned |
| Backend | FastAPI (Python) | ✅ In use |
| Database | PostgreSQL | ✅ In use · Redis caching under evaluation |
| AI | OpenAI GPT-4o for replies, GPT-4o-mini for reading trip details | ✅ In use |
| Auth | One-time code by phone or email | ✅ In use · SMS and email delivery next |
| TTS / Audio | ElevenLabs API | 🗓️ Planned |
| Maps | Mapbox GL JS (OpenStreetMap fallback if cost exceeds $500/month) | 🗓️ Planned |
| Place Verification | Google Places API | 🗓️ Planned |
| Flight Data | Amadeus API | 🗓️ Planned |
| Hosting | Railway or Render | 🗓️ Planned |
| Realtime Alerts | AviationStack (flights) + Google Places webhooks | 🗓️ Planned |

> **Note:** sign-in is a custom one-time-code system rather than Supabase Auth as first specified. Whether to migrate, and when to add Redis, are listed under Open Questions.

---

## 10. Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| AI hallucinations (wrong place data) | High | Critical | Validate every AI place suggestion against Google Places API before display. Never show unvalidated place as green badge. |
| ElevenLabs TTS cost at scale | Medium | High | Cache audio after first generation. Offer text-only mode for low-data users. |
| Google Places API cost overrun | Medium | High | Cache all place data aggressively. Batch API calls. Hard monthly spend limit. |
| User drops off before completing itinerary | High | Medium | Streaming output. No login wall until save. |
| Data privacy breach (passport, dietary, location) | Low | Critical | Encrypt all PII at rest. Never log sensitive fields. |
| Go Local content quality | Medium | High | Curate initial dataset for top 20 South Asian traveler destinations manually. Community-sourced after launch. |
| Partner matching safety | Medium | Critical | In-app messaging only. Verified profiles. Report + block on every card. |
| Mapbox cost at scale | Medium | Medium | Switch to OpenStreetMap + Leaflet if Mapbox >$500/month |
| AI model downtime | Low | Critical | Fallback to cached itinerary templates for top 50 destinations during outage. |
| Competitor copies features | High | Medium | Speed is the moat. South Asia focus and brand (Hamsafar) are harder to copy. |

---

## 11. Edge Cases

### Authentication & Session
| Edge Case | Expected Behavior |
|-----------|------------------|
| User taps "Start planning" (guest) mid-trip then signs up | Guest session data (itinerary, chat history) is merged into the new account automatically |
| User signs in with Google but previously used email OTP | Accounts are merged if email matches; user is notified once |
| Apple Sign-In returns a relay email (e.g. `xyz@privaterelay.appleid.com`) | Store relay email; allow user to add a real email later for notifications |
| User creates account on web, tries mobile OAuth | Same session token works; profile syncs within 3 seconds |
| OTP or magic link expires before user taps it | Show "resend link" option; old link returns a clear expiry message, not a generic error |
| User signs up twice with different social providers (same email) | Merge accounts; show "We've linked your Google and Apple accounts" |
| Session token expires mid-trip (during Live Trip mode) | Silently refresh token in background; never interrupt an active trip with a login wall |

### AI Chat & Itinerary Generation
| Edge Case | Expected Behavior |
|-----------|------------------|
| User asks for a destination Hamsafar has no verified data for | AI discloses limited data, asks if user wants a best-effort plan with explicit uncertainty markers |
| User enters contradictory constraints ("$100 budget, 5-star hotels, 14 days in Tokyo") | AI flags the contradiction explicitly: "Your budget and accommodation preference conflict — want me to adjust one?" |
| User's trip dates span a public holiday with mass closures (e.g. Golden Week Japan) | AI proactively warns: "Golden Week — expect crowds and closures. Want me to plan around it?" |
| User changes destination after a full itinerary is built | AI asks "Start fresh or adapt?" — adapts if same region, restarts if continent changes |
| AI references a place that has permanently closed | Google Places validation catches it before display; AI suggests verified alternative automatically |
| User sends a voice message in a noisy environment (low transcription confidence) | Show transcription with "Did you mean: [text]?" and a correction input before sending |
| Network drops mid-generation (streaming cuts off) | Show last partial output; offer "Continue from here" button |
| User's budget is below minimum viable for destination (e.g. $50 for Tokyo, 7 days) | AI surfaces reality check gently: "Tokyo usually costs $X/day minimum — here's how to stretch $50 further" |
| AI generates more than 8 stops/day in Relaxed mode | System cap at 6 stops/day in Relaxed mode; AI silently trims and notes it |
| Two users simultaneously editing the same shared group itinerary | Last-write-wins with conflict toast: "Priya also updated Day 3 — view her version?" |

### Audio Narration (Screen 5)
| Edge Case | Expected Behavior |
|-----------|------------------|
| ElevenLabs API is down | Fallback to cached audio if available; if not, show text-only mode with a "🎧 Audio unavailable" label |
| User has no headphones and audio would play publicly | Audio defaults to muted; user must tap play explicitly (no autoplay) |
| Audio narration generated in wrong language | Language detected from user profile; default to English if unset |
| Place has no audio content yet | "Hamsafar is still learning about this spot" placeholder; offer text description instead |
| User plays audio offline for a place not yet cached | Show "Download for offline" prompt; don't play silence |

### Go Local Mode (Screen 6)
| Edge Case | Expected Behavior |
|-----------|------------------|
| No Go Local data available for destination | Mode toggle is visible but greyed; "Coming soon for [City]" message |
| Go Local place has closed since it was curated | Flagged as "Needs verification" with amber badge; not marked green |
| User switches Tourist ↔ Local rapidly | Debounce: mode switches after 500ms hold to prevent accidental toggles |
| All Go Local gems near user are fully closed today | AI proactively surfaces next-day alternatives |

### Partner Matching (Screen 7)
| Edge Case | Expected Behavior |
|-----------|------------------|
| No travelers found for selected destination + date | "No matches yet — be the first to go to [city] in [month]" with notification opt-in |
| Match sends inappropriate message in-app | Report + block available; message flagged for human review within 24 hours |
| Match's trip dates shift after connection | Both users notified of schedule change; match score recalculated |
| User under 18 attempts to use partner matching | Feature hidden for accounts under 18 (age collected at sign-up) |
| Two users match and one cancels trip | Cancel triggers notification to match; connection archived, not deleted |

### Budget Tracker (Screen 9)
| Edge Case | Expected Behavior |
|-----------|------------------|
| Flight prices change significantly between plan and booking | Budget bar updates; alert if new price pushes user >10% over budget |
| Amadeus API returns no results for a route | Fallback to Google Flights deep link with pre-filled params |
| User sets budget to $0 or blank | Default to "I'll set this later" state; no budget bar shown until set |
| Currency rates unavailable (API down) | Show last-cached rate with "Rate as of [date]" label; never show blank |
| User adds an activity that exceeds remaining budget | Inline warning: "This adds $X — you'll be $Y over budget. Want a cheaper alternative?" |

### Live Trip Mode (Screen 10)
| Edge Case | Expected Behavior |
|-----------|------------------|
| Flight delayed by >3 hours | AI proactively replans day 1 and sends push notification |
| User is offline when a closure alert fires | Alert delivered when connectivity resumes; shown in chat with timestamp |
| Geofence trigger fires in wrong city (GPS drift) | 100m accuracy threshold; ignored if confidence <80% |
| User's phone battery is critically low (<10%) | App enters low-power mode: disables background location, keeps itinerary visible |
| Destination adds an unexpected entry restriction | AI surfaces "Travel advisory updated" card with official source link |
| User arrives a day early (date mismatch) | AI notices check-in date conflict, asks "Did your plans change?" before replanning |
| Two consecutive places are 45+ min apart with only 30 min scheduled | AI flags the gap: "This walk is tighter than it looks — want me to adjust?" |

### Carousel & Auth
| Edge Case | Expected Behavior |
|-----------|------------------|
| Carousel auto-advance races with user swipe | Swipe always wins; reset auto-advance timer after each manual interaction |
| User opens app for the first time on a slow connection (carousel images not loaded) | Emoji placeholders render instantly; images progressive-load without layout shift |
| OAuth popup blocked by mobile browser | In-app browser fallback; "Allow popups for Hamsafar" instruction shown |
| Sign-up email already exists in system | "Looks like you have an account — log in instead?" with pre-filled email |
| User hits back button during OAuth flow | Return to splash cleanly; no broken auth state |

---

## 12. Out of Scope (MVP)

- Native iOS / Android app (PWA first)
- Carbon footprint tracking
- Visa application processing
- Car hire booking
- Payments processing (link to OTA partner for v1.1)
- Multi-language support (English only at launch)
- WhatsApp integration (Phase 2)
- Video narration (audio only at MVP)

---

## 13. AI Character — Hamsafar

The AI presents as a single unified character — not a generic chatbot, not multiple personas.

### Visual identity
- **Shape:** Animated terracotta orb (`#c17a5e` → `#a0522d` gradient), three concentric pulse rings, floating animation, blinking eyes
- **Mood states:** happy (default) · thinking (dots) · excited (wider smile)
- **Reference:** Inspired by Meta AI Muse and OpenAI dots — organic, warm, alive-feeling

### Voice + personality
- Speaks AND chats — both voice and text available from the same interface
- Tone: like a well-travelled best friend, never transactional
- Never says "I can help you with that" — always reacts with personality first
- Example copy: "psst — I've been to 500+ destinations and I never get tired of planning trips 🌍"
- Input placeholder: "spill the dream… I'll make it real ✨"

### Multi-agent backend (single face, specialist agents behind)
The user always talks to Hamsafar. Internally, Hamsafar routes to specialist agents:

| Agent | Responsibility |
|-------|---------------|
| Planner agent | Day-by-day itineraries, destination suggestions |
| Budget agent | Cost calculation, deals, spend tracking |
| Booking agent | Flights + hotels via Amadeus / Skyscanner |
| Companion agent | Live trip mode — alerts, gate info, local tips |
| Social agent | Captions, reviews, trip summary post-trip |

User never sees the handoff. This is the target architecture.

---

## 14. Go-to-Market Plan

### Phase 0 — Build in Public (weeks 1–8)
- Live-code Hamsafar on Substack / Medium series
- Target: 500 waitlist signups
- Channels: X/LinkedIn dev audience, r/solotravel, r/digitalnomad, ProductHunt "coming soon"
- Hook: "Building an AI travel planner for the South Asian diaspora — in public"

### Phase 1 — MVP Launch (weeks 8–12)
**Pricing:**
- Free: 3 trip plans/month, no booking, no audio guides
- Pro: ₹499/month ($7) — unlimited trips, audio guides, Go Local, partner matching

**Viral hooks:**
- Trust badges ("Hamsafar verified this info 3 days ago") — shareable credibility
- Diaspora positioning ("finally an AI that knows you need a visa")
- Go Local mode — hidden gems nobody else shows

### Phase 2 — PMF Validation (weeks 12–20)
- North star metric: Weekly Active Planners (WAPs)
- Target: 40% Week 4 retention
- Activation: first completed itinerary within 3 minutes

---

## 15. Open Questions

1. Which OTA API for booking — Amadeus (full API, complex) or Skyscanner Affiliate (simpler, less control)?
2. Google Places API vs. Foursquare for place verification — cost vs. data quality tradeoff?
3. Freemium vs. subscription pricing — how many free itineraries before paywall?
4. WhatsApp integration for South Asia market — Phase 1 or Phase 2?
5. Should the Go Local dataset be manually curated or community-contributed from day one?
6. ElevenLabs voice selection — single Hamsafar voice or personalized per user preference?
7. Partner matching safety verification — phone-only or allow social OAuth (Google, LinkedIn)?
8. Keep the custom one-time-code sign-in or move to Supabase Auth?
9. Add Redis for session caching now, or once traffic needs it?
