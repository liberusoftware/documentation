# Liberu Banking API: Physical, Virtual & Disposable Cards

- **Package identifier:** `module-banking-cards-issuing-api`
- **Route namespace:** `/api/v1/banking/cards`
- **Core domain:** [core/cards-issuing.md](../core/cards-issuing.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
