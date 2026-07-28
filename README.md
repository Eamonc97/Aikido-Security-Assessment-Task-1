# Network Activation Agent

**A technical design for activating a 7,300+ connection LinkedIn network at scale - built as supporting material for Aikido Security's Task 1: "Who you know."**

> **Status: design document.** This repo is deliberately not implemented. It contains the architecture, agent flows, compliance posture, and phased build plan for the system described below. The point is to show how I think about building this, not to ship it before day one.

---

## The commercial problem

I have 7,300+ LinkedIn connections built over 7 years selling cloud and cybersecurity in DACH and EMEA - at least half are DACH-based. That network is too large to work manually and too valuable to blast with generic automation.

My network activation plan has three pillars. This repo documents the technical design for the third:

1. **Associations and alliances (manual)** - I held partnerships with the key DACH security and internet-industry associations during my Cloud & Cyber Security Expo Frankfurt years: ISC2, Bitkom, eco - Verband der Internetwirtschaft, Cloud Security Alliance, OWASP, Cybersecurity Magazine. I will reactivate those contacts directly: where Aikido fits their members' needs, and which member events in the next 3 months create GTM opportunities.
2. **Partner-approach GTM (manual)** - mapping my contacts inside current Aikido partners (AWS - strong network, Microsoft, and others), introducing individual stakeholders (AEs, demand gen, GTM roles) to Aikido, and exploring co-sell and combined GTM plays into their customer base.
3. **The network agents (this repo)** - the 1st-degree LinkedIn network is the long tail. Two agents tier and prepare it so my manual time goes where relationships and seniority justify it.

The agents exist so pillars 1 and 2 get my time. Relationship work stays manual by design.

The rest of this document covers pillar 3.

**Principle: automate the research, not the relationship.**

## The two agents

### Agent 1 - End User Network Agent
Finds technical buyers (CISO, CTO, Security Engineering, DevOps, DevSecOps, SOC, IT leadership) in my existing 1st-degree network, enriches and tiers them:

- **Tier 1** (all C-suite and equivalents): manual, personalised outreach from me
- **Tier 2** (everyone else): automated LinkedIn-first reconnection sequence. Any reply triggers a Slack notification, exits the contact from automation, and hands the conversation to me

Details: [docs/agent-1-end-user.md](docs/agent-1-end-user.md)

### Agent 2 - Line of Business Agent
Finds connections in non-technical roles (marketing, sales, C-suite) at tech companies, identifies the relevant security/engineering leaders at their company, and drafts a personalised intro request.

This agent researches and drafts only. **I send every intro request personally** - intro asks trade on goodwill, and a templated ask destroys exactly the value it tries to use.

Details: [docs/agent-2-lob.md](docs/agent-2-lob.md)

## Architecture

```mermaid
flowchart TD
    A["LinkedIn 1st-degree network<br/>7,300+ connections"] --> B["Filter<br/>titles + industries + DACH"]
    B --> C["Agent 1<br/>technical titles"]
    B --> D["Agent 2<br/>LoB at tech companies"]
    D -->|"dedup on LinkedIn URL"| C

    C --> E["Lusha enrichment"]
    D --> E
    E --> F[("Supabase<br/>EU region, RLS")]

    F --> G{"Suppression check<br/>HubSpot: customers,<br/>open opps, partners"}
    G -->|suppressed| H["Excluded"]
    G -->|clear| I{"Tiering<br/>C-suite = Tier 1<br/>always manual"}

    I -->|Tier 1| J["Manual outreach<br/>by me"]
    I -->|Tier 2| K["Automated LinkedIn<br/>sequence, rate-limited"]
    I -->|"Agent 2 contacts"| L["Drafted intro requests<br/>sent manually by me"]

    K -->|reply| M["Slack notification<br/>exit automation"]
    J --> N["HubSpot<br/>activity + pipeline"]
    M --> N
    L --> N
```

## Human-in-the-loop by design

High-value prospects are never automated. The MVP tiering rule is deliberately simple:

- **All C-suite contacts are Tier 1** - CISO, CTO, CIO and equivalents, whether surfaced by Agent 1 or Agent 2. Manual, personalised outreach from me, always.
- Everything else is Tier 2 and eligible for the automated sequence, with a human handoff on first reply.

### Beyond the MVP - advanced prioritisation signals

Signals considered for later versions, once the basic pipeline is proven:

- **Segment fit**: Mid-Market (250-2,500 employees) flagged as the core focus of the role; Enterprise (2,500+ employees) escalated to Tier 1 for manual handling
- **Headcount growth**, particularly developer hiring velocity - a growing engineering team is a growing attack surface and a buying signal for developer-first security
- **Funding rounds** - recently funded companies invest in tooling and security posture

## Compliance posture

This system is designed for a security company's scrutiny, in the strictest B2B market in Europe.

- **LinkedIn**: 1st-degree connections only - people who accepted my connection request. Conservative rate limits. No scraping beyond my own network.
- **Email (Germany/UWG)**: LinkedIn-first sequencing. Email is used only where a prior business relationship exists. No cold email to scraped addresses.
- **GDPR**: personal data of DACH residents is stored in Supabase (EU region, row-level security), with a deletion routine for non-responders. `data/` and `.env` are gitignored from the first commit - personal data never enters version control.
- **Suppression list**: existing Aikido customers, open opportunities, and active partner contacts are excluded via HubSpot cross-check before any outreach.

Full detail: [docs/compliance.md](docs/compliance.md)

## Stack

| Component | Tool | Why |
|---|---|---|
| Network source | LinkedIn Sales Navigator | filtering by title, industry, geography |
| Enrichment | Lusha | primary provider - most recent hands-on experience |
| Storage | Supabase (EU) | Postgres + RLS, EU data residency, used in my personal projects |
| CRM | HubSpot | suppression checks, activity logging, pipeline attribution |
| Notifications | Slack | reply alerts, human handoff |

## What gets measured

The system is instrumented from day one, so real numbers replace assumptions fast:

- Contacts identified, enriched, and tiered per agent
- Reply rate per sequence step, and automated vs manual outreach compared
- Meetings booked, with intro-sourced meetings tracked separately in HubSpot for pipeline attribution
- Suppression hits - a health check that the exclusion logic is working

## Build plan

Phased roadmap in [plan.md](plan.md):

1. **v1** - filter, export, dedup, suppression check
2. **v2** - enrichment, scoring, tiering
3. **v3** - outreach sequencing, Slack handoff, HubSpot sync
