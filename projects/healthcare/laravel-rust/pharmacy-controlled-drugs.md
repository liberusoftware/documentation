# Liberu Health Full-Stack Laravel Rust: Pharmacy Stock, Batches & Controlled Drugs

- **Host repository:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Feature](../features/pharmacy-controlled-drugs.md) · [Core](../core/pharmacy-controlled-drugs.md) · [API](../api/pharmacy-controlled-drugs.md)

## Rust (Axum / Tokio / SQLx) Specification
- **Router & Extractors:** Axum handlers under `/api/v1/pharmacy/inventory` with typed `State<AppState>` and server-resolved `TenantContext` (`tenant_id`, `organisation_id`, `site_id`, ABAC claims).
- **Persistence (SQLx):** Compile-time checked PostgreSQL queries with `sqlx::Transaction`, UTC + clinical `effective_at`, and `WHERE id = $1 AND tenant_id = $2 AND version = $3` optimistic locking.
- **API/FHIR & Inertia Parity:** `serde` `snake_case` DTOs matching OpenAPI 3.1 (`MedicationKnowledge, SupplyDelivery`), RFC 9457 Problem Details, and `cargo test` two-tenant `404` concealment suites.
- **Safety:** Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.
