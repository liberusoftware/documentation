# Liberu Music Label Core: Touring, Settlements & Merchandising

- **Package identifier:** `module-music-label-live-touring-merch`
- **Category:** Commerce & Live
- **Feature spec:** [features/live-touring-merch.md](../features/live-touring-merch.md)

## Domain & Persistence Contract
- **Owns:** Tour routing, venue settlements, festival appearances, physical vinyl/CD pressing runs, and D2C merch coordination.
- **Entities / Tables:** `tours, tour_dates, venue_settlements, pressing_runs, merch_items` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
