# Liberu Health Full-Stack Laravel Rust: Consent, Legal Basis & Disclosure

- **Host repository:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Feature](../features/consent-governance.md) · [Core](../core/consent-governance.md) · [API](../api/consent-governance.md)

## Rust (Axum / Tokio / SQLx) Specification
- **Router & Extractors:** Axum handlers under `/api/v1/healthcare/consent` with typed `State<AppState>` and server-resolved `TenantContext` (`tenant_id`, `organisation_id`, `site_id`, ABAC claims).
- **Persistence (SQLx):** Compile-time checked PostgreSQL queries with `sqlx::Transaction`, UTC + clinical `effective_at`, and `WHERE id = $1 AND tenant_id = $2 AND version = $3` optimistic locking.
- **API/FHIR & Inertia Parity:** `serde` `snake_case` DTOs matching OpenAPI 3.1 (`Consent`), RFC 9457 Problem Details, and `cargo test` two-tenant `404` concealment suites.
- **Safety:** Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.
