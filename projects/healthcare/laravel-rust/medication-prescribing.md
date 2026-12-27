# Liberu Health Laravel Rust: Medication Catalogue & Prescribing

- **Crate / Repository:** `module-healthcare-medication-prescribing-laravel-rust` (`liberu-healthcare-medication-prescribing`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/medication-prescribing.md) · [API](../api/medication-prescribing.md) · [Inertia React](../react/medication-prescribing.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `medication_products, medication_requests, prescription_items, medication_statements, reconciliations` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-medication-prescribing-react-inertia`, plus optional `/api/v1/clinical/medications` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.
