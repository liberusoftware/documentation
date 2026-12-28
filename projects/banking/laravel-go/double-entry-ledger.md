# Liberu Banking Full-Stack Laravel Go: Core Double-Entry Ledger & Balances

- **Host repository:** [`project-banking-laravel-go`](https://github.com/liberusoftware/project-banking-laravel-go)
- **Specs:** [Feature](../features/double-entry-ledger.md) · [Core](../core/double-entry-ledger.md) · [API](../api/double-entry-ledger.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter mounted at `/api/v1/banking/ledger` with auth, `team_id` context injection, `Idempotency-Key` middleware, and `X-Correlation-ID` propagation.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions using `int64` minor/atomic units (zero `float64` for money) and optimistic `version` checks.
- **Inertia 3 & DTO Parity:** `encoding/json` `snake_case` structs matching OpenAPI 3.1 + RFC 9457 Problem Details; `go test -race ./...` unit and cross-tenant `404` tests.
