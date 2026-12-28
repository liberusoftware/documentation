# Liberu Banking API: Physical, Virtual & Disposable Cards

- **Package identifier:** `module-banking-cards-issuing-api`
- **Route namespace:** `/api/v1/banking/cards`
- **Core domain:** [core/cards-issuing.md](../core/cards-issuing.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/cards` | List physical, virtual, and disposable cards |
| `POST` | `/api/v1/banking/cards` | Issue new virtual, disposable, or physical card (Idempotency-Key) |
| `PATCH` | `/api/v1/banking/cards/{id}/controls` | Update freeze state, spending limits, MCC, or geo rules |
| `POST` | `/api/v1/banking/cards/webhooks/auth` | Signed card-processor real-time authorization webhook |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
