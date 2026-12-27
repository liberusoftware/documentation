# Liberu Music Label Core: Marketing, EPKs & Promo Campaigns

- **Package identifier:** `module-music-label-marketing-promo`
- **Category:** Marketing & Sync
- **Feature spec:** [features/marketing-promo.md](../features/marketing-promo.md)

## Domain & Persistence Contract
- **Owns:** Release campaign timelines, pre-save links, electronic press kits (EPKs), watermarked promo links, and press outreach.
- **Entities / Tables:** `promo_campaigns, epks, promo_links, press_contacts, playlist_pitches` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
