# Compliance posture

This system is designed for a security company's scrutiny, in one of the strictest B2B markets in Europe. This document is the detailed backing for the compliance summary in the [README](../README.md).

## LinkedIn

- **1st-degree connections only.** Every contact in this system is someone who has already accepted a connection request from me. No searching, scraping, or contacting 2nd/3rd-degree profiles.
- **Conservative rate limits.** The automated sequence (Agent 1, Tier 2) sends at a deliberately low daily volume, well under LinkedIn's own limits, to look and behave like normal manual usage rather than bulk automation.
- **No scraping beyond my own network.** Enrichment (Lusha) supplements company and role data; it does not pull additional LinkedIn profiles beyond the connections I already have.

## Email (Germany - UWG)

Germany's Gesetz gegen den unlauteren Wettbewerb (UWG) restricts unsolicited commercial email more strictly than the EU baseline (ePrivacy Directive / GDPR alone). Practically, this means:

- The default channel is LinkedIn, not email, for exactly this reason.
- Email is used only where a prior business relationship already exists with that specific contact (for example, we have exchanged emails before, or met in a professional context that establishes a relationship) - not simply because they are a LinkedIn connection.
- No cold email is sent to any address sourced from enrichment data without that pre-existing relationship.

## GDPR

The contacts in this system are, in large part, personal data of DACH residents (name, job title, company, LinkedIn URL, enrichment data). The design treats this as personal data processing from the start, not as an afterthought:

- **Lawful basis.** Outreach to existing 1st-degree connections relies on legitimate interest (Art. 6(1)(f) GDPR) - there is an existing professional relationship (the connection itself), the processing is proportionate (business contact data, not sensitive categories), and the contact can object or disconnect at any time. This is a materially different basis than cold outreach to people with no prior relationship, which this system does not do.
- **Data minimisation.** Only the fields needed for filtering, enrichment, and outreach are stored (see the `contacts` and `enrichment` tables in [architecture.md](architecture.md#storage-model-supabase)). No unrelated personal data is collected.
- **Storage.** Supabase, EU region, with row-level security scoping all tables to my account. Data does not leave the EU.
- **Retention and deletion.** Non-responders (contacts who complete the outreach sequence without replying) are subject to a deletion routine rather than indefinite retention - the specific retention window is an implementation decision for the build phase, not fixed in this design doc.
- **Processors.** Lusha (enrichment), HubSpot (CRM), and Supabase (storage) act as processors/sub-processors for this data. Using them requires their standard data processing agreements to be in place before any real contact data is processed - this is a prerequisite for implementation, not something this design doc can satisfy on its own.
- **Version control hygiene.** `data/` and `.env` are gitignored from the first commit in this repo (see [.gitignore](../.gitignore)). Personal data and credentials never enter version control, even in a real implementation branched from this design.

## Suppression list

Before any contact is scored or contacted, it is checked against a suppression list pulled from HubSpot:

- Existing Aikido customers
- Open opportunities
- Active partner contacts

This runs before scoring and tiering, not after, so a suppressed contact never generates an outreach candidate in the first place. Suppression hits are also tracked as a metric (see the [README](../README.md#what-gets-measured)) - a high suppression rate would be a signal that the filter criteria need tightening, not just noise to ignore.

## Human-in-the-loop as a compliance control, not just a sales one

The tiering rule (all C-suite contacts routed to manual outreach) is framed elsewhere in this repo as a relationship-quality decision, but it is also a compliance control: the contacts most likely to be sensitive about automated outreach, or most visible if something goes wrong, are the contacts a human is messaging directly. Automation is scoped to the lower-stakes, higher-volume tail of the network by design.
