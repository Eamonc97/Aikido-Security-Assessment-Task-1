# Project Brief: Network Activation Agent

## Context

I have 7,300+ LinkedIn connections, at least half in the DACH region, built over 7 years selling cloud and cybersecurity (Cloud & Cyber Security Expo Frankfurt, then AWS/GCP partner sales at Ankercloud).

The assessment task is: "Tap into your existing network to kickstart your time at Aikido Security."

My full answer has three pillars. This repo covers pillar 3 only.

1. **Associations and alliances (manual)** - reactivating partnership contacts at ISC2, Bitkom, eco - Verband der Internetwirtschaft, Cloud Security Alliance, OWASP, and Cybersecurity Magazine from my expo years: member fit, upcoming DACH events, GTM opportunities.
2. **Partner-approach GTM (manual)** - my contacts inside current Aikido partners (AWS - strong network, Microsoft, others): stakeholder intros, co-sell, combined GTM.
3. **The network agents (this repo)** - tiering the 7,300-connection long tail so manual time goes to pillars 1 and 2, and to Tier 1 relationships.

The agents exist so the relationship work gets my time. Automate the research, not the relationship.

## The two agents

### Agent 1: End User Network Agent

Goal: identify technical buyers in my existing 1st-degree network and automate initial outreach only to lower-priority contacts. High-priority contacts (CISOs, CTOs, senior security leaders) get a manual, personalised approach from me.

Flow:

1. Filter my 1st-degree connections by technical job titles (CISO, CTO, CIO, Security Engineer, DevOps, DevSecOps, SOC, IT leadership, etc.) and DACH location.
2. Export core fields: first name, last name, company, job title, LinkedIn URL, country, city.
3. Enrich via Lusha (primary enrichment provider).
4. Cross-check against a suppression list (existing Aikido customers, open opportunities, active partner contacts) pulled from HubSpot before any outreach.
5. Score and tier: Tier 1 (senior/ICP direct hits and strong personal connections) means manual outreach by me; Tier 2 means an automated LinkedIn-first sequence.
6. Tier 2 sequence: LinkedIn message 1 (reconnection plus news, no ask), LinkedIn message 2 (soft ask), final follow-up. Email only where a prior relationship exists, due to German B2B email rules.
7. On reply: Slack notification, contact exits automation, I take over manually.
8. Sync qualified activity to HubSpot.

### Agent 2: Line of Business Agent

Goal: identify connections in non-technical roles (marketing, sales, C-suite) at tech companies, and prepare warm intro requests to their security/engineering colleagues. This agent does research and drafting only - I send every intro request personally, because intro asks trade on goodwill and cannot be automated without destroying conversion.

Flow:

1. Filter 1st-degree connections by tech-industry categories (Software Development, Computer and Network Security, IT Services and IT Consulting, Technology Information and Internet, Data Infrastructure and Analytics, IT System Custom Software Development, Computer Games, Artificial Intelligence).
2. Exclude anyone already captured by Agent 1 (dedup on LinkedIn URL).
3. Enrich each contact's company: who are the relevant security/engineering leaders there (Lusha).
4. Score by proxy relationship signals.
5. Draft a personalised intro request per contact.
6. I review and send manually. Replies trigger a Slack notification and are logged.

## Key design decisions

- **Human-in-the-loop by design**: high-value prospects are never automated. The MVP tiering rule is deliberately simple: all C-suite (CISO, CTO, CIO and equivalents) are Tier 1 regardless of which agent surfaced them - manual outreach only. Everything else is Tier 2, automated with human handoff on reply.
- **Advanced prioritisation signals (post-MVP roadmap, not in v1)**: segment fit (Mid-Market 250-2,500 employees as core role focus; Enterprise 2,500+ escalated to Tier 1), developer headcount growth as a buying signal for developer-first security, recent funding rounds.
- **Compliance posture is a first-class section** (see [docs/compliance.md](docs/compliance.md)):
  - LinkedIn: 1st-degree connections only (people who accepted my connection), conservative rate limits, no scraping beyond my own network.
  - Email: Germany has strict B2B cold email rules (UWG), so the sequence is LinkedIn-first; email only where a prior relationship exists.
  - GDPR: personal data of DACH residents. Storage in Supabase with the EU region selected, row-level security, and a deletion routine for non-responders. `data/` and `.env` are gitignored from commit one - personal data never enters version control.
- **Suppression list before any sends**: HubSpot cross-check for customers, open opportunities, and partner contacts.
- **Storage**: Supabase (EU-hosted Postgres). I have hands-on experience with it from personal projects.
- **Stack (hypothetical for this design)**: LinkedIn Sales Navigator, Lusha, HubSpot, Slack, Supabase.

## Measurement

No hard numeric targets here - everything is hypothetical at this stage and the doc should not set a bar. Instead, the system is designed to measure, from day one:

- Contacts identified, enriched, and tiered, per agent.
- Reply rate per sequence step, automated vs. manual compared.
- Meetings booked, with intro-sourced meetings tracked separately in HubSpot.
- Suppression hits, as a health check on the exclusion logic.
