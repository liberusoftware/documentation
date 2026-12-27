# Liberu Music Label Core: Sync Licensing & PRO/CMO Publishing

- **Package identifier:** `module-music-label-sync-publishing`
- **Category:** Marketing & Sync
- **Feature spec:** [features/sync-publishing.md](../features/sync-publishing.md)

## Domain & Persistence Contract
- **Owns:** Sync briefs, track pitching, cue sheets, sync quotes/licenses, and PRO/CMO registrations (PRS, PPL, MCPS, ASCAP, BMI).
- **Entities / Tables:** `sync_briefs, sync_pitches, sync_licenses, cue_sheets, pro_registrations` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
