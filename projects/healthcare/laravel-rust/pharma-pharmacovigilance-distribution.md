# Liberu Health Laravel Rust: Pharmacovigilance, Recalls & GDP Distribution

- **Crate / Repository:** `module-healthcare-pharma-pharmacovigilance-distribution-laravel-rust` (`liberu-healthcare-pharma-pharmacovigilance-distribution`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/pharma-pharmacovigilance-distribution.md) · [API](../api/pharma-pharmacovigilance-distribution.md) · [Inertia React](../react/pharma-pharmacovigilance-distribution.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `safety_signals, pv_cases, recall_notices, serialised_units, distribution_shipments, cold_chain_excursions` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-pharma-pharmacovigilance-distribution-react-inertia`, plus optional `/api/v1/pharma/pharmacovigilance` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.
