# Liberu Music Label API: DAW Master Handoff Bridge (Read-Only Contract)

- **Package identifier:** `module-music-label-daw-release-bridge-api`
- **Route namespace:** `/api/v1/label/daw-bridge`
- **Core domain:** [core/daw-release-bridge.md](../core/daw-release-bridge.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
