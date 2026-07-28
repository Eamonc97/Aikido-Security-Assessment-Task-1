# Agent 2: Line of Business Agent

## Goal

Identify connections in non-technical roles (marketing, sales, C-suite) at tech companies, and prepare warm intro requests to their security/engineering colleagues. This agent researches and drafts only - I send every intro request personally.

## Why this agent exists, and why it stops short of sending

A warm intro from a marketing or sales contact to their security or engineering colleague is one of the highest-conversion paths into a company, precisely because it trades on a real relationship. That is also exactly why it cannot be automated end to end: a templated intro ask sent without my involvement reads as spam and burns the relationship it is trying to use. This agent exists to do the research that makes a good intro ask possible - who to ask, who to ask about - and stops before the ask itself.

## Flow

### 1. Filter

Filter 1st-degree connections by tech-industry categories:

- Software Development
- Computer and Network Security
- IT Services and IT Consulting
- Technology, Information and Internet
- Data Infrastructure and Analytics
- IT System Custom Software Development
- Computer Games
- Artificial Intelligence

This is an industry-category filter, independent of job title - the point of this agent is specifically to find non-technical contacts at technical companies.

### 2. Dedup against Agent 1

Exclude anyone already captured by Agent 1, using LinkedIn URL as the dedup key. A contact should be worked by exactly one agent, so there is a single, unambiguous outreach owner and no risk of a contact receiving two unrelated automated touches.

### 3. Enrich the company, not just the contact

For each remaining contact's company, use Lusha to identify the relevant security or engineering leaders there - the actual intro target. This is a company-level enrichment step, distinct from Agent 1's contact-level enrichment, because the useful output here is "who should this contact introduce me to," not more detail on the contact themselves.

### 4. Score by proxy relationship signals

Score contacts by proxy signals for relationship strength - for example, connection tenure, mutual connections, or shared history (former colleague, event contact) where available. This score determines the order I work through drafted intro requests; it does not gate anything automatically, since every request is reviewed before it goes anywhere.

### 5. Draft the intro request

Draft a personalised intro request per contact: who I am asking about, why, and a short reason the ask makes sense for both sides. The draft is a starting point for me to personalise further, not finished copy.

### 6. Manual review and send

I review and send every intro request personally. Replies are logged and trigger a Slack notification, using the same handoff pattern as Agent 1's Tier 2 sequence (see [architecture.md](architecture.md#tier-2-reply-and-handoff-sequence)), so all reply handling in the system works the same way regardless of which agent originated the contact.

## What gets written at each stage

| Stage | Contact state written |
|---|---|
| Filter | Matches tech-industry criteria |
| Dedup | Confirmed not present in Agent 1's output |
| Company enrichment | Candidate intro targets at the contact's company |
| Scoring | Proxy relationship score |
| Drafting | Draft intro request text, status: pending review |
| Send | Sent timestamp, sent by me |
| Reply | Replied flag, logged in HubSpot |

## Explicitly out of scope for this agent

- Sending any intro request automatically, under any condition.
- Messaging the intro target (the security/engineering leader) directly - this agent only prepares the ask to the connection who can make the introduction.
- Working a contact already owned by Agent 1.
