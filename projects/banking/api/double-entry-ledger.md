# Liberu Banking API: Core Double-Entry Ledger & Balances

- **Package identifier:** `module-banking-double-entry-ledger-api`
- **Route namespace:** `/api/v1/banking/ledger`
- **Core domain:** [core/double-entry-ledger.md](../core/double-entry-ledger.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/ledger/accounts/{id}/entries` | Cursor-paginated immutable ledger statement |
| `POST` | `/api/v1/banking/ledger/journals` | Internal service-only balanced journal posting (`LedgerPostingContract`) |
| `POST` | `/api/v1/banking/ledger/holds/{id}/release` | Release expired or reversed authorization hold |
| `GET` | `/api/v1/banking/ledger/reconciliations` | List partner settlement reconciliation batches & variances |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
