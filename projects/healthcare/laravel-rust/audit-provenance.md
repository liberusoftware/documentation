# Liberu Health Laravel Rust: Audit, Provenance & Record Signing

- **Crate / Repository:** `module-healthcare-audit-provenance-laravel-rust` (`liberu-healthcare-audit-provenance`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/audit-provenance.md) · [API](../api/audit-provenance.md) · [Inertia React](../react/audit-provenance.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `audit_events, provenance_records, record_signatures, amendment_history, retention_policies` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-audit-provenance-react-inertia`, plus optional `/api/v1/healthcare/audit` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
