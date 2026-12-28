# Liberu Banking API: Domestic, SEPA, SWIFT & P2P Payments

- **Package identifier:** `module-banking-payments-transfers-api`
- **Route namespace:** `/api/v1/banking/payments`
- **Core domain:** [core/payments-transfers.md](../core/payments-transfers.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/payments` | List cursor-paginated transfers with rail status |
| `POST` | `/api/v1/banking/payments` | Initiate P2P, domestic, SEPA, or SWIFT payment (Idempotency-Key + SCA) |
| `POST` | `/api/v1/banking/payments/links` | Create shareable payment link / QR request |
| `POST` | `/api/v1/banking/payments/standing-orders` | Create or pause recurring standing order |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
