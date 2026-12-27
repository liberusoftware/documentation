# Liberu Health Laravel Rust: Hospital ADT, Wards & Bed Management

- **Crate / Repository:** `module-healthcare-hospital-adt-laravel-rust` (`liberu-healthcare-hospital-adt`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/hospital-adt.md) · [API](../api/hospital-adt.md) · [Inertia React](../react/hospital-adt.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `admissions, transfers, discharges, wards, beds, bed_allocations` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-hospital-adt-react-inertia`, plus optional `/api/v1/hospital/adt` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
