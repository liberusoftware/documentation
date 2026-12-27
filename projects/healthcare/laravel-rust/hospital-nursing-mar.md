# Liberu Health Laravel Rust: Nursing Observations & eMAR

- **Crate / Repository:** `module-healthcare-hospital-nursing-mar-laravel-rust` (`liberu-healthcare-hospital-nursing-mar`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/hospital-nursing-mar.md) · [API](../api/hospital-nursing-mar.md) · [Inertia React](../react/hospital-nursing-mar.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `nursing_observations, early_warning_scores, medication_administrations, mar_schedules` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-hospital-nursing-mar-react-inertia`, plus optional `/api/v1/hospital/nursing` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
