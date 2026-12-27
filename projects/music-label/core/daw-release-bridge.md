# Liberu Music Label Core: DAW Master Handoff Bridge (Read-Only Contract)

- **Package identifier:** `module-music-label-daw-release-bridge`
- **Category:** Integrations
- **Feature spec:** [features/daw-release-bridge.md](../features/daw-release-bridge.md)

## Domain & Persistence Contract
- **Owns:** Optional decoupled bridge importing approved master audio, stems, BPM/key, and ISRC metadata from Liberu Music DAW without modifying DAW internals.
- **Entities / Tables:** `daw_handoff_packages, imported_master_refs, stem_manifests, handoff_acks` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
