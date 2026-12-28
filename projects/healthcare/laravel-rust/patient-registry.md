# Liberu Health Full-Stack Laravel Rust: Patient Registry & Identity Matching

- **Host repository:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Feature](../features/patient-registry.md) · [Core](../core/patient-registry.md) · [API](../api/patient-registry.md)

## Rust (Axum / Tokio / SQLx) Specification
- **Router & Extractors:** Axum handlers under `/api/v1/healthcare/patients` with typed `State<AppState>` and server-resolved `TenantContext` (`tenant_id`, `organisation_id`, `site_id`, ABAC claims).
- **Persistence (SQLx):** Compile-time checked PostgreSQL queries with `sqlx::Transaction`, UTC + clinical `effective_at`, and `WHERE id = $1 AND tenant_id = $2 AND version = $3` optimistic locking.
- **API/FHIR & Inertia Parity:** `serde` `snake_case` DTOs matching OpenAPI 3.1 (`Patient, RelatedPerson`), RFC 9457 Problem Details, and `cargo test` two-tenant `404` concealment suites.
- **Safety:** No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.
