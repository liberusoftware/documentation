# Liberu Health Laravel Rust: Pharma Product Master & Batch Genealogy

- **Crate / Repository:** `module-healthcare-pharma-manufacturing-batch-laravel-rust` (`liberu-healthcare-pharma-manufacturing-batch`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/pharma-manufacturing-batch.md) · [API](../api/pharma-manufacturing-batch.md) · [Inertia React](../react/pharma-manufacturing-batch.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `medicinal_products, formulations, manufacturing_orders, material_lots, batches, batch_genealogy` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-pharma-manufacturing-batch-react-inertia`, plus optional `/api/v1/pharma/manufacturing` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Full forward/backward lot traceability; equipment calibration/status checks before batch execution.
