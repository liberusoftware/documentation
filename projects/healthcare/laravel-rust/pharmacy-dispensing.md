# Liberu Health Laravel Rust: Pharmacy Dispensing & Clinical Screening

- **Crate / Repository:** `module-healthcare-pharmacy-dispensing-laravel-rust` (`liberu-healthcare-pharmacy-dispensing`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/pharmacy-dispensing.md) · [API](../api/pharmacy-dispensing.md) · [Inertia React](../react/pharmacy-dispensing.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `dispense_orders, clinical_checks, dispenses, substitutions, counselling_records, claims` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-pharmacy-dispensing-react-inertia`, plus optional `/api/v1/pharmacy/dispensing` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
