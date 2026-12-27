# Liberu Music Label Core: Label & DSP Performance Analytics

- **Package identifier:** `module-music-label-label-analytics`
- **Category:** Analytics
- **Feature spec:** [features/label-analytics.md](../features/label-analytics.md)

## Domain & Persistence Contract
- **Owns:** Cross-DSP streaming telemetry, territory heatmaps, playlist placement tracking, and release ROI attribution.
- **Entities / Tables:** `dsp_metrics_daily, playlist_placements, territory_streams, release_roi_snapshots` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
