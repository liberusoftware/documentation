# Liberu Banking API: Membership Plans, Cashback & Rewards

- **Package identifier:** `module-banking-subscriptions-perks-api`
- **Route namespace:** `/api/v1/banking/plans`
- **Core domain:** [core/subscriptions-perks.md](../core/subscriptions-perks.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/plans` | List available membership tiers, pricing & allowances |
| `POST` | `/api/v1/banking/plans/subscribe` | Upgrade/downgrade membership tier (Idempotency-Key) |
| `GET` | `/api/v1/banking/plans/rewards` | Fetch reward points balance, earn history & partner redemptions |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
