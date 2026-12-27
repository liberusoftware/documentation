# Liberu Music Label Core: Catalog, Releases, Tracks & Identifiers

- **Package identifier:** `module-music-label-catalog-releases`
- **Category:** Label Core
- **Feature spec:** [features/catalog-releases.md](../features/catalog-releases.md)

## Domain & Persistence Contract
- **Owns:** Release lifecycle (albums, EPs, singles), tracklists, UPC/EAN, ISRC, ISWC, master/artwork metadata, and release versioning.
- **Entities / Tables:** `releases, tracks, release_tracks, isrc_allocations, upc_codes, audio_masters, artwork_assets` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
