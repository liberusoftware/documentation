# Liberu Music Label API: Marketing, EPKs & Promo Campaigns

- **Package identifier:** `module-music-label-marketing-promo-api`
- **Route namespace:** `/api/v1/label/marketing`
- **Core domain:** [core/marketing-promo.md](../core/marketing-promo.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
