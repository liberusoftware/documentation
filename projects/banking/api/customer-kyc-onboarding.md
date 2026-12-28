# Liberu Banking API: Customer Identity, KYC/KYB & Onboarding

- **Package identifier:** `module-banking-customer-kyc-onboarding-api`
- **Route namespace:** `/api/v1/banking/onboarding`
- **Core domain:** [core/customer-kyc-onboarding.md](../core/customer-kyc-onboarding.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
