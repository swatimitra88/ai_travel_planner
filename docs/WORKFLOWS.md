# Hamsafar workflows

How people move through Hamsafar today, and where each journey is heading.

**✅ Live** means it works in the current build. **🗓️ Planned** means it's designed in the [PRD](../PRD.md) but not built yet.

1. [The journey at a glance](#1-the-journey-at-a-glance)
2. [Signing in with a one-time code](#2-signing-in-with-a-one-time-code)
3. [Planning a trip in chat](#3-planning-a-trip-in-chat)
4. [How Hamsafar decides what to ask next](#4-how-hamsafar-decides-what-to-ask-next)
5. [Sending a trip request](#5-sending-a-trip-request)
6. [Where it's heading: one face, many agents](#6-where-its-heading-one-face-many-agents)

---

## 1. The journey at a glance

The full traveler journey, from first idea to sharing the memories. Filled boxes are live today; dashed boxes are planned.

```mermaid
flowchart LR
    A["Dream<br/>Tell Hamsafar what you want"] --> B["Plan<br/>Destination cards and budget"]
    B --> C["Request<br/>Send a trip request"]
    C --> D["Book<br/>Flights and hotels in chat"]
    D --> E["Travel<br/>Live trip companion"]
    E --> F["Share<br/>Captions, reviews, badges"]
    classDef live fill:#C17A5E,stroke:#A0522D,color:#ffffff
    classDef planned fill:#FFF8F0,stroke:#C17A5E,stroke-dasharray:5 5,color:#5C4033
    class A,B,C live
    class D,E,F planned
```

---

## 2. Signing in with a one-time code

**Status:** ✅ Live

No passwords. You sign in with your phone number or email and a 6-digit code.

```mermaid
flowchart TD
    A(["Open Hamsafar"]) --> B{"Already signed in<br/>on this device?"}
    B -- Yes --> CHAT(["Chat with Hamsafar"])
    B -- No --> C["Enter phone number or email"]
    C --> D["Choose whether to stay signed in"]
    D --> E["Send verification code"]
    E --> F["6-digit code created<br/>valid for 10 minutes"]
    F --> G["Enter the code"]
    G --> H{"Code correct<br/>and not expired?"}
    H -- No --> I["Error message<br/>try again"]
    I --> G
    I -. "go back for a new code" .-> C
    H -- Yes --> J["Signed in<br/>30 days if staying signed in, otherwise 1 day"]
    J --> CHAT
```

**Edge cases handled:** expired code, wrong code, and an expired session on return (you're sent back to sign in).

> **Note:** in this early build the code is shown on screen in development mode. Sending it by SMS or email is the next step before launch.

---

## 3. Planning a trip in chat

**Status:** ✅ Live

Everything happens in one conversation. Replies stream in as they're written, and rich cards appear right inside the chat.

```mermaid
sequenceDiagram
    actor You
    participant App as Chat app
    participant API as Backend
    participant Reader as Trip-detail reader
    participant DB as Destination database
    participant AI as Hamsafar AI
    You->>App: Bali in December, 2 of us, around ₹1.2L
    App->>API: Send message
    API->>Reader: What trip details are in this message?
    Reader-->>API: Budget, travelers, dates, style, purpose
    Note over API: Merged into your session, so nothing is asked twice
    API->>DB: Find destinations that fit the budget, type and region
    DB-->>API: Top 5 matches, best rated first
    API->>AI: Reply as Hamsafar, using only these destinations
    AI-->>API: Reply streams back
    API-->>App: Text appears word by word
    API-->>App: Destination cards and quick-reply chips
    opt You ask about cost, and budget, group size and days are known
        API-->>App: Budget breakdown
    end
    App-->>You: One conversation, with rich cards inline
```

**What the trip-detail reader picks up:** your name, total or per-person budget, number of travelers, trip length, travel style (budget, mid-range or luxury), destination type, preferred regions, dates, trip purpose (honeymoon, family, solo, friends or work), visa preference and how close you are to booking.

**Why answers are grounded:** Hamsafar is only allowed to recommend destinations that came back from the database, so it can't invent places.

---

## 4. How Hamsafar decides what to ask next

**Status:** ✅ Live

Hamsafar feels like a friend, not a form. It asks one thing at a time and never asks for something you've already said.

```mermaid
flowchart TD
    M["Your message"] --> K["Update what Hamsafar knows about you"]
    K --> Q{"Anything important<br/>still missing?"}
    Q -- Yes --> N["Ask ONE warm question<br/>with quick-reply chips"]
    N --> M
    Q -- No --> R["Suggest destinations as cards"]
    R --> S{"Ready to go?"}
    S -- "Tell me more" --> M
    S -- "Let's do it" --> T(["Trip request"])
```

**Order of questions when details are missing:**

| # | Asks about | Example |
|---|---|---|
| 1 | Your name | What should I call you? |
| 2 | Trip purpose | Honeymoon, family, solo, friends |
| 3 | Trip length | A long weekend or two weeks? |
| 4 | Budget | Total or per person, in rupees |
| 5 | Destination type | Beach, mountains, city, adventure, culture, wildlife |
| 6 | Travel dates | Month or season |
| 7 | Group size | How many are going |

---

## 5. Sending a trip request

**Status:** ✅ Live

When you're ready, Hamsafar turns the conversation into a trip request without leaving the chat.

```mermaid
flowchart TD
    A["You say 'let's do it'<br/>or tap 'Plan this trip' on a card"] --> B["Trip request form opens<br/>with the destination filled in"]
    B --> C["Name, phone, travel date,<br/>travelers, trip length, purpose,<br/>any special requests"]
    C --> V{"Details valid?"}
    V -- No --> W["Helpful message on the field<br/>to fix"]
    W --> C
    V -- Yes --> D["Request saved as Pending"]
    D --> E(["'Trip enquiry received!'<br/>confirmation card in the chat"])
    E -.-> F["🗓️ Planned: a travel partner confirms<br/>and the trip is booked in chat"]
    classDef planned fill:#FFF8F0,stroke:#C17A5E,stroke-dasharray:5 5,color:#5C4033
    class F planned
```

---

## 6. Where it's heading: one face, many agents

**Status:** 🗓️ Planned

You only ever talk to Hamsafar. Behind that one face, specialist agents handle each part of the trip, and you never see the handoff.

```mermaid
sequenceDiagram
    actor You
    participant H as Hamsafar
    participant P as Planner agent
    participant B as Budget agent
    participant K as Booking agent
    participant C as Companion agent
    participant S as Social agent
    You->>H: 5 days in Kyoto with my parents in April
    H->>P: Build a day-by-day plan
    H->>B: Check it fits the budget
    P-->>H: Itinerary
    B-->>H: Cost split and savings
    H-->>You: Here's your plan, shall I hold flights?
    You->>H: Yes please
    H->>K: Hold flights and a hotel
    K-->>H: Options held
    H-->>You: Done, here are your options
    Note over You,C: During the trip
    C-->>H: Gate changed
    H-->>You: Heads up, your gate just moved
    Note over You,S: After the trip
    H->>S: Draft captions and a review
    S-->>H: Drafts ready
    H-->>You: Want to share these?
```

| Agent | Looks after |
|---|---|
| Planner | Destination ideas and day-by-day itineraries |
| Budget | Costs, deals and spend tracking |
| Booking | Flights and hotels through travel partners |
| Companion | Live help on the trip: flight alerts, closures, re-planning |
| Social | Captions, reviews and a trip summary to share |
