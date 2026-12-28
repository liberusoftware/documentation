# Liberu Health Full-Stack Laravel Rust: Medication Catalogue & Prescribing

- **Host repository:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Feature](../features/medication-prescribing.md) · [Core](../core/medication-prescribing.md) · [API](../api/medication-prescribing.md)

## Rust (Axum / Tokio / SQLx) Specification
- **Router & Extractors:** Axum handlers under `/api/v1/clinical/medications` with typed `State<AppState>` and server-resolved `TenantContext` (`tenant_id`, `organisation_id`, `site_id`, ABAC claims).
- **Persistence (SQLx):** Compile-time checked PostgreSQL queries with `sqlx::Transaction`, UTC + clinical `effective_at`, and `WHERE id = $1 AND tenant_id = $2 AND version = $3` optimistic locking.
- **API/FHIR & Inertia Parity:** `serde` `snake_case` DTOs matching OpenAPI 3.1 (`Medication, MedicationRequest, MedicationStatement`), RFC 9457 Problem Details, and `cargo test` two-tenant `404` concealment suites.
- **Safety:** Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.
