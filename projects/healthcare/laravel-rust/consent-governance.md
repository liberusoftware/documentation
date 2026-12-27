# Liberu Health Laravel Rust: Consent, Legal Basis & Disclosure

- **Crate / Repository:** `module-healthcare-consent-governance-laravel-rust` (`liberu-healthcare-consent-governance`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/consent-governance.md) · [API](../api/consent-governance.md) · [Inertia React](../react/consent-governance.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `consent_records, consent_provisions, legal_bases, disclosure_logs, erasure_requests` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-consent-governance-react-inertia`, plus optional `/api/v1/healthcare/consent` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.
