# Liberu Music Label API: Artist & Manager Self-Service Portal

- **Package identifier:** `module-music-label-artist-portal-api`
- **Route namespace:** `/api/v1/label/artist-portal`
- **Core domain:** [core/artist-portal.md](../core/artist-portal.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
