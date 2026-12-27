# Liberu Health Laravel Rust: Practitioner Registry & Registrations

- **Crate / Repository:** `module-healthcare-practitioner-registry-laravel-rust` (`liberu-healthcare-practitioner-registry`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/practitioner-registry.md) · [API](../api/practitioner-registry.md) · [Inertia React](../react/practitioner-registry.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `practitioners, practitioner_registrations, qualifications, practitioner_affiliations` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-practitioner-registry-react-inertia`, plus optional `/api/v1/healthcare/practitioners` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.
