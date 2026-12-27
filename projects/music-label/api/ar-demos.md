# Liberu Music Label API: A&R Demos & Talent Scouting

- **Package identifier:** `module-music-label-ar-demos-api`
- **Route namespace:** `/api/v1/label/ar`
- **Core domain:** [core/ar-demos.md](../core/ar-demos.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
