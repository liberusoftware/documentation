# Liberu Health Full-Stack Laravel Rust: Laboratory Analytics, QC & Result Escalation

- **Host repository:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Feature](../features/laboratory-analytics-results.md) · [Core](../core/laboratory-analytics-results.md) · [API](../api/laboratory-analytics-results.md)

## Rust (Axum / Tokio / SQLx) Specification
- **Router & Extractors:** Axum handlers under `/api/v1/laboratory/results` with typed `State<AppState>` and server-resolved `TenantContext` (`tenant_id`, `organisation_id`, `site_id`, ABAC claims).
- **Persistence (SQLx):** Compile-time checked PostgreSQL queries with `sqlx::Transaction`, UTC + clinical `effective_at`, and `WHERE id = $1 AND tenant_id = $2 AND version = $3` optimistic locking.
- **API/FHIR & Inertia Parity:** `serde` `snake_case` DTOs matching OpenAPI 3.1 (`DiagnosticReport, Observation`), RFC 9457 Problem Details, and `cargo test` two-tenant `404` concealment suites.
- **Safety:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
