# Liberu Banking API: Spend Analytics, Budgets & Net Worth

- **Package identifier:** `module-banking-budgeting-analytics-api`
- **Route namespace:** `/api/v1/banking/analytics`
- **Core domain:** [core/budgeting-analytics.md](../core/budgeting-analytics.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/analytics/spend` | Aggregated spend by category, merchant & period |
| `PUT` | `/api/v1/banking/analytics/budgets/{category}` | Set or update monthly category budget threshold |
| `GET` | `/api/v1/banking/analytics/net-worth` | Unified fiat + crypto + shares net worth series |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
