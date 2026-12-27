# Liberu Music Label — Development Guide

1. Start from the matching `project-boilerplate-*` host.
2. Install direct drop-in Boilerplate foundation modules (`identity-core`, `organizations-teams`, `roles-permissions`, `files-media`, `audit`, `notifications`, `webhooks`, `settings`, `search`).
3. Implement Music Label domain modules (`module-music-label-*`) with strict `imprint_id`/`team_id` isolation, integer minor-unit royalties, and basis-point split invariants (`sum == 10000`).
4. Connect Accounting, Billing, CRM, Ecommerce, CMS, and optional Music DAW only through the contracts in [REUSE-AND-CONTRACTS.md](REUSE-AND-CONTRACTS.md).
