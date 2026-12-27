# Liberu Music Label Core: A&R Demos & Talent Scouting

- **Package identifier:** `module-music-label-ar-demos`
- **Category:** Label Core
- **Feature spec:** [features/ar-demos.md](../features/ar-demos.md)

## Domain & Persistence Contract
- **Owns:** Demo submission intake, A&R listening queues, scoring, feedback, clearance checks, and signing approval workflows.
- **Entities / Tables:** `demo_submissions, ar_evaluations, scouting_notes, signing_proposals` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
