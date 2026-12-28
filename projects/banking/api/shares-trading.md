# Liberu Banking API: Fractional Shares, ETFs & Commodities

- **Package identifier:** `module-banking-shares-trading-api`
- **Route namespace:** `/api/v1/banking/trading`
- **Core domain:** [core/shares-trading.md](../core/shares-trading.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/trading/instruments` | Search equities, ETFs, and commodities |
| `POST` | `/api/v1/banking/trading/orders` | Submit fractional/whole-share market or limit order (Idempotency-Key) |
| `GET` | `/api/v1/banking/trading/positions` | Retrieve live portfolio positions, cost basis & P&L |
| `GET` | `/api/v1/banking/trading/corporate-actions` | List dividend payouts, splits & tax withholdings |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
