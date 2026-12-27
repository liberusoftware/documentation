# Liberu Music Label Core: Artist & Manager Self-Service Portal

- **Package identifier:** `module-music-label-artist-portal`
- **Category:** Portals
- **Feature spec:** [features/artist-portal.md](../features/artist-portal.md)

## Domain & Persistence Contract
- **Owns:** Artist/manager workspace for release status, pre-release previews, streaming analytics, royalty statements, and asset uploads.
- **Entities / Tables:** `portal_invitations, artist_announcements, statement_downloads, asset_approvals` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
