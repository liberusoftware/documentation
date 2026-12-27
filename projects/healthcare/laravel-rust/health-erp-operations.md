# Liberu Health Laravel Rust: Liberu Health ERP (Finance, Workforce & Assets)

- **Crate / Repository:** `module-healthcare-health-erp-operations-laravel-rust` (`liberu-healthcare-health-erp-operations`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/health-erp-operations.md) · [API](../api/health-erp-operations.md) · [Inertia React](../react/health-erp-operations.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `health_invoices, insurer_claims, purchase_orders, rota_assignments, medical_assets, contracts` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-health-erp-operations-react-inertia`, plus optional `/api/v1/health-erp` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
