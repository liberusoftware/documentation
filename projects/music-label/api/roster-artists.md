# Liberu Music Label API: Roster, Artists & Collaborators

- **Package identifier:** `module-music-label-roster-artists-api`
- **Route namespace:** `/api/v1/label/artists`
- **Core domain:** [core/roster-artists.md](../core/roster-artists.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
