# Liberu Health Laravel Rust: Liberu Doctor Clinician Workspace

- **Crate / Repository:** `module-healthcare-doctor-workspace-laravel-rust` (`liberu-healthcare-doctor-workspace`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/doctor-workspace.md) · [API](../api/doctor-workspace.md) · [Inertia React](../react/doctor-workspace.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `clinician_worklists, task_queues, result_acknowledgements, clinical_inbox_items` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-doctor-workspace-react-inertia`, plus optional `/api/v1/doctor-workspace` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
