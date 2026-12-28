# Liberu Health Core: Laboratory Analytics, QC & Result Escalation

- **Package identifier:** `module-healthcare-laboratory-analytics-results`
- **Product family:** Liberu Laboratory
- **Feature specification:** [features/laboratory-analytics-results.md](../features/laboratory-analytics-results.md)

## PostgreSQL Schema & Persistence Contract
All canonical tables use UUIDv7 primary keys, `tenant_id` / `organisation_id` indexed first with RLS, UTC + clinical `effective_at` timestamps, and optimistic `version` locking:
- **`lab_worklists`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`qc_runs`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`lab_results`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`result_components`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`critical_escalations`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`lab_reports`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`

## Actions, Queries & Outbox Events
- **Owns:** Analytical worklists, instrument interfaces, quality control, result validation, critical-result escalation, and reports.
- **Write Actions:** Explicit transactional command actions (`DB::transaction(...)`) with `Idempotency-Key` deduplication and optimistic `version` verification.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never exposing raw ORM models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits protected entity/correlation references only—zero PHI on general message buses.

## Authorization & Clinical Safety
- **Policy Enforcement:** Server-side RBAC + ABAC (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose of use, consent/legal basis); cross-tenant lookups return `404`.
- **Safety Controls:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
