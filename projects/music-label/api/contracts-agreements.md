# Liberu Music Label API: Recording & Distribution Agreements

- **Package identifier:** `module-music-label-contracts-agreements-api`
- **Route namespace:** `/api/v1/label/contracts`
- **Core domain:** [core/contracts-agreements.md](../core/contracts-agreements.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
