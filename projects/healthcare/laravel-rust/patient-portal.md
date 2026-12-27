# Liberu Health Laravel Rust: Liberu Patient Portal & Self-Service

- **Crate / Repository:** `module-healthcare-patient-portal-laravel-rust` (`liberu-healthcare-patient-portal`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/patient-portal.md) · [API](../api/patient-portal.md) · [Inertia React](../react/patient-portal.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `portal_accounts, proxy_relationships, patient_messages, release_policies` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-patient-portal-react-inertia`, plus optional `/api/v1/patient-portal` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Strong identity proofing; respect record-release embargoes and proxy/representation boundaries; no domain logic in client.
