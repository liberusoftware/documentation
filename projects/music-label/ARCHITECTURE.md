# Liberu Music Label — Architecture & Domain Boundaries

## Modular Monolith & Bounded Contexts
Each of the 14 label modules owns its PostgreSQL schema/tables, migrations, invariants, policies, actions, queries, and transactional outbox events. Multi-imprint tenancy uses `team_id` / `imprint_id` with fail-closed server-side resolution and `404` cross-tenant concealment.

## Financial & Identifier Integrity
- Use integer minor units (`i64`/`int64`) + ISO-4217 currency for all advances, recoupment balances, and royalty payouts; use fixed-point basis points (`0..10000`) for ownership splits totaling exactly `10000` (100.00%).
- Validate ISRC, ISWC, UPC/EAN, IPI, and ISNI formats at domain boundaries.
- Store audio masters, stems, and artwork in encrypted S3-compatible object storage with SHA-256 checksums, never in SQL blobs.
