# Liberu Music Label Core: Recording & Distribution Agreements

- **Package identifier:** `module-music-label-contracts-agreements`
- **Category:** Rights & Legal
- **Feature spec:** [features/contracts-agreements.md](../features/contracts-agreements.md)

## Domain & Persistence Contract
- **Owns:** Recording contracts, 360 deals, distribution-only deals, advance/recoupment terms, option periods, and e-signature tracking.
- **Entities / Tables:** `label_contracts, contract_terms, option_periods, recoupment_rules, contract_amendments` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
