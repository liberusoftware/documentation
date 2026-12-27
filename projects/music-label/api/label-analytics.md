# Liberu Music Label API: Label & DSP Performance Analytics

- **Package identifier:** `module-music-label-label-analytics-api`
- **Route namespace:** `/api/v1/label/analytics`
- **Core domain:** [core/label-analytics.md](../core/label-analytics.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
