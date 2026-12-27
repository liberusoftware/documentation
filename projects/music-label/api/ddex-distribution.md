# Liberu Music Label API: DDEX Delivery & DSP Distribution

- **Package identifier:** `module-music-label-ddex-distribution-api`
- **Route namespace:** `/api/v1/label/distribution`
- **Core domain:** [core/ddex-distribution.md](../core/ddex-distribution.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
