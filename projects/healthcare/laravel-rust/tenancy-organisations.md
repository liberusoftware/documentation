# Liberu Health Laravel Rust: Tenancy, Organisations & Locations

- **Crate / Repository:** `module-healthcare-tenancy-organisations-laravel-rust` (`liberu-healthcare-tenancy-organisations`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/tenancy-organisations.md) · [API](../api/tenancy-organisations.md) · [Inertia React](../react/tenancy-organisations.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `tenants, organisations, sites, departments, locations, care_teams, memberships` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-tenancy-organisations-react-inertia`, plus optional `/api/v1/healthcare/organisations` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
