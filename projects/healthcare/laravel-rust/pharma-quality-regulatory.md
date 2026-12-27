# Liberu Health Laravel Rust: Pharma QMS, Deviations, CAPA & Submissions

- **Crate / Repository:** `module-healthcare-pharma-quality-regulatory-laravel-rust` (`liberu-healthcare-pharma-quality-regulatory`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/pharma-quality-regulatory.md) · [API](../api/pharma-quality-regulatory.md) · [Inertia React](../react/pharma-quality-regulatory.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `in_process_controls, deviations, capas, change_controls, quality_releases, stability_studies` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-pharma-quality-regulatory-react-inertia`, plus optional `/api/v1/pharma/quality` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
