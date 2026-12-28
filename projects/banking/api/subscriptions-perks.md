# Liberu Banking API: Membership Plans, Cashback & Rewards

- **Package identifier:** `module-banking-subscriptions-perks-api`
- **Route namespace:** `/api/v1/banking/plans`
- **Core domain:** [core/subscriptions-perks.md](../core/subscriptions-perks.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
