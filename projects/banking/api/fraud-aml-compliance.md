# Liberu Banking API: Fraud Detection, AML & Regulatory Hooks

- **Package identifier:** `module-banking-fraud-aml-compliance-api`
- **Route namespace:** `/api/v1/banking/compliance`
- **Core domain:** [core/fraud-aml-compliance.md](../core/fraud-aml-compliance.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/api/v1/banking/compliance/evaluate` | Synchronous pre-flight risk evaluation for payments/cards/crypto |
| `GET` | `/api/v1/banking/compliance/cases` | List open AML/fraud investigation cases |
| `POST` | `/api/v1/banking/compliance/cases/{id}/decision` | Record analyst disposition & release/confirm hold (step-up + audit) |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
