# Liberu Health Laravel Rust: Emergency Department & Theatre Workflows

- **Crate / Repository:** `module-healthcare-hospital-emergency-theatre-laravel-rust` (`liberu-healthcare-hospital-emergency-theatre`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/hospital-emergency-theatre.md) · [API](../api/hospital-emergency-theatre.md) · [Inertia React](../react/hospital-emergency-theatre.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `ed_attendances, triage_assessments, theatre_sessions, surgical_cases, perioperative_checklists` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-hospital-emergency-theatre-react-inertia`, plus optional `/api/v1/hospital/acute` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
