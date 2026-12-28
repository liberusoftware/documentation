# Liberu Banking API: Personal Credit, Overdrafts & BNPL

- **Package identifier:** `module-banking-lending-credit-api`
- **Route namespace:** `/api/v1/banking/credit`
- **Core domain:** [core/lending-credit.md](../core/lending-credit.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/api/v1/banking/credit/applications` | Submit overdraft, loan, or BNPL eligibility check |
| `GET` | `/api/v1/banking/credit/facilities` | List active credit facilities & amortization schedules |
| `POST` | `/api/v1/banking/credit/facilities/{id}/repay` | Execute manual or early repayment (Idempotency-Key) |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
