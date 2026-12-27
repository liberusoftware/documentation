# Liberu Health Laravel Rust: Laboratory Orders & Specimen Chain of Custody

- **Crate / Repository:** `module-healthcare-laboratory-orders-specimens-laravel-rust` (`liberu-healthcare-laboratory-orders-specimens`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/laboratory-orders-specimens.md) · [API](../api/laboratory-orders-specimens.md) · [Inertia React](../react/laboratory-orders-specimens.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `lab_orders, specimens, specimen_containers, custody_events, accession_records` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-laboratory-orders-specimens-react-inertia`, plus optional `/api/v1/laboratory/orders` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
