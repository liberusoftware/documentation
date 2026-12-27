# Liberu Health Laravel Rust: Observations, Vitals, Allergies & Procedures

- **Crate / Repository:** `module-healthcare-observations-allergies-laravel-rust` (`liberu-healthcare-observations-allergies`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/observations-allergies.md) · [API](../api/observations-allergies.md) · [Inertia React](../react/observations-allergies.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `observations, vital_sign_sets, allergies, adverse_reactions, procedures` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-observations-allergies-react-inertia`, plus optional `/api/v1/clinical/observations` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
