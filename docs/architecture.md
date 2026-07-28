# Architecture

This document expands on the high-level diagram in the [README](../README.md) with the data flow, the reply/handoff sequence, and how the `src/` modules map onto each pipeline stage.

## Pipeline overview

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

The pipeline is intentionally linear and inspectable: every contact moves through filter, enrich, suppress, tier, then either a manual or automated outreach path. There is no step where a contact leaves the pipeline without a recorded reason (suppressed, tiered, or replied).

## Tier 2 reply and handoff sequence

The one place automation is running unattended is the Tier 2 LinkedIn sequence. The sequence diagram below is the detail that matters most for a security-conscious reviewer: what happens the moment a real person replies.

```mermaid
sequenceDiagram
    participant Seq as Outreach sequencer
    participant LI as LinkedIn
    participant DB as Supabase
    participant Slack as Slack
    participant Me as Me (manual)

    Seq->>LI: Send message 1 (reconnection, no ask)
    LI-->>Seq: Delivered
    Seq->>DB: Log send + timestamp

    alt Contact replies
        LI-->>Seq: Reply webhook/poll
        Seq->>DB: Mark contact as replied, exit automation
        Seq->>Slack: Notify me with contact + thread link
        Slack-->>Me: Notification
        Me->>LI: Take over conversation manually
    else No reply within window
        Seq->>LI: Send message 2 (soft ask)
        Seq->>DB: Log send + timestamp
        alt Contact replies
            LI-->>Seq: Reply webhook/poll
            Seq->>DB: Mark contact as replied, exit automation
            Seq->>Slack: Notify me with contact + thread link
            Slack-->>Me: Notification
            Me->>LI: Take over conversation manually
        else No reply within window
            Seq->>LI: Send final follow-up
            Seq->>DB: Log send + mark sequence complete
        end
    end
```

A reply at any step is a hard exit from automation. The sequencer never sends a scheduled message to a contact who has replied - this is a gate on the send step, not a best-effort check, because sending an automated message after a human reply is the single worst outcome this design has to avoid.

## Component map

Each pipeline stage maps to one `src/` module. This is the intended division of responsibility for implementation, not a description of working code.

| Stage | Module | Responsibility |
|---|---|---|
| Filter + export | `src/scraper/` | Read 1st-degree connections, apply title/industry/geography filters, export core fields per agent |
| Enrichment | `src/enrichment/` | Lusha client: take a filtered contact, return enriched company and role data |
| Suppression + tiering | `src/scoring/` | HubSpot suppression check, tiering rule (C-suite always Tier 1), scoring for Tier 2 ordering |
| Outreach | `src/outreach/` | Tier 2 LinkedIn sequence state machine, Agent 2 intro-request drafting |
| CRM sync | `src/crm/` | HubSpot suppression lookups and activity/pipeline writes |
| Notifications | `src/notifications/` | Slack reply alerts and handoff messages |

## Storage model (Supabase)

All contact-level state lives in one EU-region Supabase project, with row-level security scoping every table to my user, since this is a single-operator system. The tables this design anticipates:

- `contacts` - core fields from the LinkedIn export, source agent, dedup key (LinkedIn URL).
- `enrichment` - Lusha response data, keyed to `contacts`.
- `tiering` - tier assignment, score, and the rule version that produced it (so tiering logic changes are auditable).
- `outreach_events` - every send, reply, and sequence-exit event, timestamped.
- `suppression_checks` - result of each HubSpot suppression lookup, so a suppressed contact's exclusion reason is always traceable.

## Non-goals for v1

- No scraping outside 1st-degree connections.
- No multi-channel orchestration beyond LinkedIn and (limited) email.
- No fully automated intro sending for Agent 2 - drafting only.
- No advanced scoring (segment fit, headcount growth, funding signals) until the basic pipeline is proven - see [plan.md](../plan.md).
