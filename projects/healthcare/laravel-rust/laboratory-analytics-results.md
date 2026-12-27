# Liberu Health Laravel Rust: Laboratory Analytics, QC & Result Escalation

- **Crate / Repository:** `module-healthcare-laboratory-analytics-results-laravel-rust` (`liberu-healthcare-laboratory-analytics-results`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/laboratory-analytics-results.md) · [API](../api/laboratory-analytics-results.md) · [Inertia React](../react/laboratory-analytics-results.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `lab_worklists, qc_runs, lab_results, result_components, critical_escalations, lab_reports` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-laboratory-analytics-results-react-inertia`, plus optional `/api/v1/laboratory/results` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
