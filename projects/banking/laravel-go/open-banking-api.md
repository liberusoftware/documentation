# Liberu Banking Full-Stack Laravel Go: Open Banking (PSD2 AIS/PIS) & Webhooks

- **Host repository:** [`project-banking-laravel-go`](https://github.com/liberusoftware/project-banking-laravel-go)
- **Specs:** [Feature](../features/open-banking-api.md) · [Core](../core/open-banking-api.md) · [API](../api/open-banking-api.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter mounted at `/api/v1/banking/open-banking` with auth, `team_id` context injection, `Idempotency-Key` middleware, and `X-Correlation-ID` propagation.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions using `int64` minor/atomic units (zero `float64` for money) and optimistic `version` checks.
- **Inertia 3 & DTO Parity:** `encoding/json` `snake_case` structs matching OpenAPI 3.1 + RFC 9457 Problem Details; `go test -race ./...` unit and cross-tenant `404` tests.
