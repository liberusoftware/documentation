# Liberu Banking API: Fraud Detection, AML & Regulatory Hooks

- **Package identifier:** `module-banking-fraud-aml-compliance-api`
- **Route namespace:** `/api/v1/banking/compliance`
- **Core domain:** [core/fraud-aml-compliance.md](../core/fraud-aml-compliance.md)

## HTTP & Contract Specification
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** Sanctum / OAuth2 scoped tokens + step-up SCA/biometric verification on sensitive actions; server-resolved `team_id` / `tenant_id`.
