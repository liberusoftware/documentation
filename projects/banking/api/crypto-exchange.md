# Liberu Banking API: Crypto Wallet, Spot Exchange & Staking

- **Package identifier:** `module-banking-crypto-exchange-api`
- **Route namespace:** `/api/v1/banking/crypto`
- **Core domain:** [core/crypto-exchange.md](../core/crypto-exchange.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/crypto/wallets` | List custodial crypto wallets & atomic balances |
| `POST` | `/api/v1/banking/crypto/orders` | Place market, limit, or recurring DCA crypto order (Idempotency-Key) |
| `POST` | `/api/v1/banking/crypto/staking` | Stake or unstake eligible digital assets |
| `GET` | `/api/v1/banking/crypto/tax-lots` | Export FIFO/LIFO realized P&L and cost-basis lots |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
