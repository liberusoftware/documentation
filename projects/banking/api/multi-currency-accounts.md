# Liberu Banking API: Multi-Currency Accounts, IBANs & Vaults

- **Package identifier:** `module-banking-multi-currency-accounts-api`
- **Route namespace:** `/api/v1/banking/accounts`
- **Core domain:** [core/multi-currency-accounts.md](../core/multi-currency-accounts.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
