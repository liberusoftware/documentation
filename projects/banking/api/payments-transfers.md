# Liberu Banking API: Domestic, SEPA, SWIFT & P2P Payments

- **Package identifier:** `module-banking-payments-transfers-api`
- **Route namespace:** `/api/v1/banking/payments`
- **Core domain:** [core/payments-transfers.md](../core/payments-transfers.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
