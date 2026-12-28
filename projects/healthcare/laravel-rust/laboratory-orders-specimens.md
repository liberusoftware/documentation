# Liberu Health Full-Stack Laravel Rust: Laboratory Orders & Specimen Chain of Custody

- **Host repository:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Feature](../features/laboratory-orders-specimens.md) · [Core](../core/laboratory-orders-specimens.md) · [API](../api/laboratory-orders-specimens.md)

## Rust (Axum / Tokio / SQLx) Specification
- **Router & Extractors:** Axum handlers under `/api/v1/laboratory/orders` with typed `State<AppState>` and server-resolved `TenantContext` (`tenant_id`, `organisation_id`, `site_id`, ABAC claims).
- **Persistence (SQLx):** Compile-time checked PostgreSQL queries with `sqlx::Transaction`, UTC + clinical `effective_at`, and `WHERE id = $1 AND tenant_id = $2 AND version = $3` optimistic locking.
- **API/FHIR & Inertia Parity:** `serde` `snake_case` DTOs matching OpenAPI 3.1 (`ServiceRequest, Specimen`), RFC 9457 Problem Details, and `cargo test` two-tenant `404` concealment suites.
- **Safety:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
