# Liberu Banking API: Multi-Brand Tenancy, Licensing Boundary & Audit

- **Package identifier:** `module-banking-platform-tenancy-audit-api`
- **Route namespace:** `/api/v1/banking/governance`
- **Core domain:** [core/platform-tenancy-audit.md](../core/platform-tenancy-audit.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
