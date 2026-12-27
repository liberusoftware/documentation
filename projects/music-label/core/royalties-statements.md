# Liberu Music Label Core: Royalties, Recoupment & Statements

- **Package identifier:** `module-music-label-royalties-statements`
- **Category:** Finance & Royalties
- **Feature spec:** [features/royalties-statements.md](../features/royalties-statements.md)

## Domain & Persistence Contract
- **Owns:** DSP sales/streaming DSR ingestion, advance recoupment, split calculations, artist royalty statements, and payout approvals.
- **Entities / Tables:** `royalty_periods, dsr_line_items, advance_balances, royalty_calculations, royalty_statements, payout_batches` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
