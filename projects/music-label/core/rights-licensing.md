# Liberu Music Label Core: Rights, Splits & Clearances

- **Package identifier:** `module-music-label-rights-licensing`
- **Category:** Rights & Legal
- **Feature spec:** [features/rights-licensing.md](../features/rights-licensing.md)

## Domain & Persistence Contract
- **Owns:** Master & publishing ownership splits, territory/term restrictions, sample clearances, and rights-conflict detection.
- **Entities / Tables:** `rights_holdings, ownership_splits, territory_rights, sample_clearances, rights_conflicts` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
