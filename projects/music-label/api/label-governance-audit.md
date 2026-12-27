# Liberu Music Label API: Label Imprints, Tenancy & Audit Governance

- **Package identifier:** `module-music-label-label-governance-audit-api`
- **Route namespace:** `/api/v1/label/governance`
- **Core domain:** [core/label-governance-audit.md](../core/label-governance-audit.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens; server-resolved `team_id` / `imprint_id`.
