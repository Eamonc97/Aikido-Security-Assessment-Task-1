# Agent 1: End User Network Agent

## Goal

Identify technical buyers in my existing 1st-degree LinkedIn network and automate initial outreach only to lower-priority contacts. High-priority contacts (CISOs, CTOs, senior security leaders) get a manual, personalised approach from me - this agent never messages them on my behalf.

## Why this agent exists

Technical buyers are the direct ICP for Aikido's code-to-cloud platform. Within 7,300+ connections, the technical-title subset is large enough that manually triaging all of it before doing any outreach would burn the time this agent is meant to free up. The agent's only job is to sort that subset so I spend my time on the contacts where seniority or relationship strength justifies it.

## Flow

### 1. Filter

Filter 1st-degree connections by:

- **Job title** keywords: CISO, CTO, CIO, Security Engineer, DevOps, DevSecOps, SOC, IT leadership, and close variants (Head of Security, VP Engineering, Platform Engineering, etc.).
- **Location**: DACH region (Germany, Austria, Switzerland).

This is a keyword and geography filter over data I already have access to as connections - no scraping outside my own network.

### 2. Export

Export the core fields needed for the rest of the pipeline: first name, last name, company, job title, LinkedIn URL, country, city. The LinkedIn URL is the dedup key used everywhere downstream, including the handoff to/from Agent 2.

### 3. Enrich

Send each exported contact to Lusha for enrichment - company size, direct contact details where available, and any additional role context Lusha exposes. Lusha is the primary provider because it is the enrichment tool I already have hands-on experience with.

### 4. Suppress

Before anything is scored or messaged, cross-check every contact against a suppression list pulled from HubSpot:

- Existing Aikido customers.
- Open opportunities.
- Active partner contacts.

A suppressed contact is excluded from this agent entirely - no automated message, no Tier 1 handoff. This check runs before scoring, not after, because the point is to never generate an outreach candidate for someone already in an active commercial relationship.

### 5. Score and tier

Every surviving contact gets one of two tiers:

- **Tier 1** - senior/ICP direct hits (CISO, CTO, CIO and equivalents) and contacts flagged as strong personal connections. Manual outreach by me, always.
- **Tier 2** - everyone else that passed the filter and suppression check. Eligible for the automated LinkedIn-first sequence.

See [Key design decisions](../README.md#human-in-the-loop-by-design) for why this rule is deliberately simple in v1.

### 6. Tier 2 outreach sequence

A three-step, LinkedIn-first sequence, illustrative structure only (no real copy is included here or anywhere in this repo):

1. **Message 1 - reconnection, no ask.** References how we know each other and something current (their company, a role change), and explicitly does not pitch anything.
2. **Message 2 - soft ask**, sent only if there is no reply to message 1. Introduces why I am reaching out, still low-pressure.
3. **Final follow-up**, sent only if there is no reply to message 2. Last touch in the sequence, then the contact is marked sequence-complete with no further automated contact.

Email is used only where a prior relationship already exists with that contact, because Germany's B2B cold email rules (UWG) do not permit cold outreach by email - see [compliance.md](compliance.md).

### 7. Reply handling

Any reply, at any step, immediately exits the contact from automation. A Slack notification is sent with the contact and thread link, and I take the conversation over manually from that point. See the sequence diagram in [architecture.md](architecture.md#tier-2-reply-and-handoff-sequence) for the exact handoff mechanics.

### 8. CRM sync

Qualified activity (sends, replies, tier assignment, suppression outcome) is synced to HubSpot so it sits alongside the rest of my pipeline activity and is attributable in reporting.

## What "qualified" looks like at each stage

| Stage | Contact state written |
|---|---|
| Filter | Matches technical title + DACH criteria |
| Enrichment | Lusha profile attached |
| Suppression | Clear / suppressed + reason |
| Tiering | Tier 1 or Tier 2 + score |
| Outreach | Sequence step reached, sent timestamps |
| Reply | Replied flag, exit timestamp, Slack notification sent |
| Sync | HubSpot activity ID |

## Explicitly out of scope for this agent

- Messaging Tier 1 contacts on my behalf, under any condition.
- Any channel other than LinkedIn and (relationship-gated) email.
- Continuing the sequence after a reply, regardless of message content.
