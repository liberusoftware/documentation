# Liberu Banking API: Customer Identity, KYC/KYB & Onboarding

- **Package identifier:** `module-banking-customer-kyc-onboarding-api`
- **Route namespace:** `/api/v1/banking/onboarding`
- **Core domain:** [core/customer-kyc-onboarding.md](../core/customer-kyc-onboarding.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/onboarding/profile` | Fetch current customer KYC/KYB profile & tier entitlements |
| `POST` | `/api/v1/banking/onboarding/kyc-sessions` | Initiate KYC document/liveness session (Idempotency-Key required) |
| `POST` | `/api/v1/banking/onboarding/kyb` | Submit KYB entity & UBO declarations |
| `POST` | `/api/v1/banking/onboarding/reviews/{id}/decision` | Compliance officer approve/reject decision (step-up auth + audit) |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
