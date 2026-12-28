# Liberu Banking API: Real-Time FX & Multi-Currency Exchange

- **Package identifier:** `module-banking-fx-currency-exchange-api`
- **Route namespace:** `/api/v1/banking/fx`
- **Core domain:** [core/fx-currency-exchange.md](../core/fx-currency-exchange.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/fx/rates` | Stream/poll live FX mid, bid, and ask rates |
| `POST` | `/api/v1/banking/fx/quotes` | Lock guaranteed FX conversion quote with TTL |
| `POST` | `/api/v1/banking/fx/conversions` | Execute locked quote atomically (Idempotency-Key) |
| `POST` | `/api/v1/banking/fx/orders` | Create auto-convert limit or stop order |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
