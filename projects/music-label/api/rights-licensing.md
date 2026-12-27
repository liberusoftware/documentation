# Liberu Music Label API: Rights, Splits & Clearances

- **Package identifier:** `module-music-label-rights-licensing-api`
- **Route namespace:** `/api/v1/label/rights`
- **Core domain:** [core/rights-licensing.md](../core/rights-licensing.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
