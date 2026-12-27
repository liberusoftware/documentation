# Liberu Music Label Core: DDEX Delivery & DSP Distribution

- **Package identifier:** `module-music-label-ddex-distribution`
- **Category:** Distribution
- **Feature spec:** [features/ddex-distribution.md](../features/ddex-distribution.md)

## Domain & Persistence Contract
- **Owns:** DDEX ERN/DSR generation, DSP delivery pipelines (Spotify, Apple Music, etc.), release scheduling, embargoes, and takedowns.
- **Entities / Tables:** `dsp_partners, ddex_deliveries, ddex_ern_packages, delivery_acks, takedown_requests` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
