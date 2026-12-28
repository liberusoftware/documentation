# Liberu Banking API: Business Banking, Expenses & Treasury

- **Package identifier:** `module-banking-business-banking-api`
- **Route namespace:** `/api/v1/banking/business`
- **Core domain:** [core/business-banking.md](../core/business-banking.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/business/approvals` | List pending maker-checker payment/payout approvals |
| `POST` | `/api/v1/banking/business/approvals/{id}/sign` | Approve or reject queued business transaction (SCA) |
| `POST` | `/api/v1/banking/business/expenses/{id}/receipt` | Attach receipt media & tax code to card expense |
| `POST` | `/api/v1/banking/business/payouts/batches` | Upload bulk CSV/JSON payout batch (Idempotency-Key) |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
