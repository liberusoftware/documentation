# Liberu Music Label API: Touring, Settlements & Merchandising

- **Package identifier:** `module-music-label-live-touring-merch-api`
- **Route namespace:** `/api/v1/label/live-merch`
- **Core domain:** [core/live-touring-merch.md](../core/live-touring-merch.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
