# Liberu Health Laravel Rust: Patient Registry & Identity Matching

- **Crate / Repository:** `module-healthcare-patient-registry-laravel-rust` (`liberu-healthcare-patient-registry`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/patient-registry.md) · [API](../api/patient-registry.md) · [Inertia React](../react/patient-registry.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `patients, patient_identifiers, patient_names, patient_addresses, representatives, identity_matches` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-patient-registry-react-inertia`, plus optional `/api/v1/healthcare/patients` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.
