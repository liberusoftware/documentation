# Liberu Banking API: Open Banking (PSD2 AIS/PIS) & Webhooks

- **Package identifier:** `module-banking-open-banking-api-api`
- **Route namespace:** `/api/v1/banking/open-banking`
- **Core domain:** [core/open-banking-api.md](../core/open-banking-api.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/api/v1/banking/open-banking/consents` | Create AIS/PIS consent & SCA redirect challenge |
| `GET` | `/api/v1/banking/open-banking/ais/accounts` | FAPI-scoped account & balance read (consent-checked) |
| `POST` | `/api/v1/banking/open-banking/pis/payments` | Initiate PSD2 payment under active PIS consent |
| `DELETE` | `/api/v1/banking/open-banking/consents/{id}` | Instant customer revocation of TPP consent |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
