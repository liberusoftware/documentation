# Liberu Banking API: Personal Credit, Overdrafts & BNPL

- **Package identifier:** `module-banking-lending-credit-api`
- **Route namespace:** `/api/v1/banking/credit`
- **Core domain:** [core/lending-credit.md](../core/lending-credit.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
