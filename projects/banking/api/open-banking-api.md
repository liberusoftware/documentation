# Liberu Banking API: Open Banking (PSD2 AIS/PIS) & Webhooks

- **Package identifier:** `module-banking-open-banking-api-api`
- **Route namespace:** `/api/v1/banking/open-banking`
- **Core domain:** [core/open-banking-api.md](../core/open-banking-api.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
