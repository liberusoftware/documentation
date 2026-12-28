# Liberu Banking API: Multi-Currency Accounts, IBANs & Vaults

- **Package identifier:** `module-banking-multi-currency-accounts-api`
- **Route namespace:** `/api/v1/banking/accounts`
- **Core domain:** [core/multi-currency-accounts.md](../core/multi-currency-accounts.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/accounts` | List cursor-paginated multi-currency accounts & balances |
| `POST` | `/api/v1/banking/accounts` | Open currency account & provision local routing details (Idempotency-Key) |
| `GET` | `/api/v1/banking/accounts/{id}/routing` | Retrieve IBAN/Sort Code/Routing numbers |
| `POST` | `/api/v1/banking/accounts/vaults` | Create Savings Vault or Pocket with optional round-up rule |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
