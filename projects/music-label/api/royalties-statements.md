# Liberu Music Label API: Royalties, Recoupment & Statements

- **Package identifier:** `module-music-label-royalties-statements-api`
- **Route namespace:** `/api/v1/label/royalties`
- **Core domain:** [core/royalties-statements.md](../core/royalties-statements.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
