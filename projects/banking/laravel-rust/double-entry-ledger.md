# Liberu Banking Full-Stack Laravel Rust: Core Double-Entry Ledger & Balances

- **Host repository:** [`project-banking-laravel-rust`](https://github.com/liberusoftware/project-banking-laravel-rust)
- **Specs:** [Feature](../features/double-entry-ledger.md) · [Core](../core/double-entry-ledger.md) · [API](../api/double-entry-ledger.md)

## Rust (Axum / Tokio / SQLx) Specification
- **Router & Handlers:** Axum handlers mounted under `/api/v1/banking/ledger` using typed `State<AppState>` and `TenantContext` extractors (`team_id` resolved server-side).
- **Persistence (SQLx):** Compile-time checked PostgreSQL queries with `sqlx::Transaction`, `i64` minor/atomic units (zero `f64` for money), and `WHERE id = $1 AND team_id = $2 AND version = $3` optimistic locking.
- **Inertia 3 & DTO Parity:** `serde` `snake_case` structs matching OpenAPI 3.1 + RFC 9457 Problem Details; `cargo test` unit, concurrency, and two-tenant `404` concealment suites.
