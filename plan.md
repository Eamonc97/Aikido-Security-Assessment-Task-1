# Build plan

This is the phased order a real implementation would follow. Each phase is scoped so it produces something checkable on its own, before the next phase adds risk. No hard numeric targets are set here - see [README.md#what-gets-measured](README.md#what-gets-measured) for what gets tracked once real data exists.

## v1 - Filter, export, dedup, suppression

**Goal:** prove the pipeline can turn the raw 1st-degree connection list into a clean, suppressed, deduplicated candidate list for both agents, with zero outreach yet.

**Deliverables:**

- Working `src/scraper/` filters for both agents' criteria (technical title + DACH for Agent 1, tech-industry category for Agent 2).
- Dedup between Agent 1 and Agent 2 outputs on LinkedIn URL.
- HubSpot suppression pull and check (`src/crm/`, `src/scoring/suppression.py`) wired against real HubSpot data.
- Contacts and suppression results persisted to Supabase (EU region, RLS configured).

**Exit criteria:** running the pipeline against my real network produces two clean, deduplicated, suppressed candidate lists, with every suppression decision traceable to a reason. No message has been sent to anyone yet.

**Risks / open questions:**

- Export mechanism from LinkedIn Sales Navigator needs to be confirmed (native export vs. an approved integration) - this must stay within LinkedIn's terms, not rely on scraping.
- HubSpot suppression data quality depends on how consistently domains/contacts are logged there today.

## v2 - Enrich, score, tier

**Goal:** turn the v1 candidate lists into tiered, actionable contact lists.

**Deliverables:**

- Lusha enrichment wired in for both contact-level (Agent 1) and company-level (Agent 2) lookups.
- Tiering rule implemented (`src/scoring/tiering.py`): C-suite and equivalents always Tier 1, everything else Tier 2.
- Proxy relationship scoring for Agent 2 (`src/outreach/intro_drafts.py` scoring input).
- Tier 1 lists exported for my manual review; Tier 2 lists ready for sequencing.

**Exit criteria:** every surviving contact has an enrichment record, a tier, and (for Tier 2) a score - reviewable before any automation goes live.

**Risks / open questions:**

- Lusha coverage/accuracy for DACH contacts specifically needs validation before trusting it for tiering decisions.
- The C-suite title match needs a maintained keyword list to avoid false negatives (title variants) without over-matching.

## v3 - Outreach sequencing, Slack handoff, HubSpot sync

**Goal:** go live with the Tier 2 automated sequence and Agent 2 drafting, with the human handoff and CRM sync working end to end.

**Deliverables:**

- Tier 2 LinkedIn sequence (`src/outreach/linkedin_sequence.py`) live, at conservative rate limits.
- Reply detection wired to Slack notifications (`src/notifications/slack_notify.py`) and hard sequence-exit on reply.
- Agent 2 intro drafts generated and queued for my manual review and send.
- Activity sync to HubSpot (`src/crm/hubspot_sync.py`) for both agents.
- Non-responder deletion routine implemented per docs/compliance.md.

**Exit criteria:** a full contact can move from raw connection to either a manual handoff or a completed automated sequence, with every step logged, before this is trusted with the full network volume rather than a small test batch.

**Risks / open questions:**

- Reply detection reliability (webhook vs. polling) affects how fast the hard exit-on-reply gate actually fires - this needs to be conservative, favouring false "treat as replied" over any chance of a double-send.
- First real batch should be small and closely watched before scaling to the full filtered list.

## After v3

Only once the above is proven: the advanced prioritisation signals mentioned in the README (segment fit, developer headcount growth, funding rounds) would be layered onto the v2 scoring step. These are explicitly not part of v1-v3.
