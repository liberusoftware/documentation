# Liberu Health Laravel Rust: Terminology & Code Systems

- **Crate / Repository:** `module-healthcare-terminology-services-laravel-rust` (`liberu-healthcare-terminology-services`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/terminology-services.md) · [API](../api/terminology-services.md) · [Inertia React](../react/terminology-services.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `code_systems, code_system_versions, concepts, value_sets, concept_maps` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-terminology-services-react-inertia`, plus optional `/api/v1/healthcare/terminology` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Pin terminology release versions per record; preserve original code, system version, and display text.
