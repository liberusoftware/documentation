# Liberu Banking API: Core Double-Entry Ledger & Balances

- **Package identifier:** `module-banking-double-entry-ledger-api`
- **Route namespace:** `/api/v1/banking/ledger`
- **Core domain:** [core/double-entry-ledger.md](../core/double-entry-ledger.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
