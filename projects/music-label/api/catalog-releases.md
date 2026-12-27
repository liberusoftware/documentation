# Liberu Music Label API: Catalog, Releases, Tracks & Identifiers

- **Package identifier:** `module-music-label-catalog-releases-api`
- **Route namespace:** `/api/v1/label/catalog`
- **Core domain:** [core/catalog-releases.md](../core/catalog-releases.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
