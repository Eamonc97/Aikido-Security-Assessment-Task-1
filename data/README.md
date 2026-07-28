# data/

This directory is where a real implementation would write local exports, enrichment results, and any intermediate contact data.

It is intentionally empty in this repo, and everything under it except this file is gitignored (see [.gitignore](../.gitignore)). Personal data - connection names, job titles, enrichment results, or anything else derived from a real network - must never enter version control, even in a private repo, let alone this public one.

This is a deliberate placeholder, not an oversight: the folder exists in the design so the intended storage location is visible in the repo structure, without ever containing real data.

In a real implementation, most of this data would live in Supabase (see [docs/architecture.md](../docs/architecture.md#storage-model-supabase)), not on disk - this folder would be reserved for local, ephemeral exports only, and would carry the same GDPR handling constraints described in [docs/compliance.md](../docs/compliance.md).
