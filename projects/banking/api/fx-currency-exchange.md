# Liberu Banking API: Real-Time FX & Multi-Currency Exchange

- **Package identifier:** `module-banking-fx-currency-exchange-api`
- **Route namespace:** `/api/v1/banking/fx`
- **Core domain:** [core/fx-currency-exchange.md](../core/fx-currency-exchange.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
