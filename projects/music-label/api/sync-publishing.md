# Liberu Music Label API: Sync Licensing & PRO/CMO Publishing

- **Package identifier:** `module-music-label-sync-publishing-api`
- **Route namespace:** `/api/v1/label/sync`
- **Core domain:** [core/sync-publishing.md](../core/sync-publishing.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
