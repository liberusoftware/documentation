# Liberu Health Core: Pharma QMS, Deviations, CAPA & Submissions

- **Package identifier:** `module-healthcare-pharma-quality-regulatory`
- **Product family:** Liberu Pharma
- **Feature specification:** [features/pharma-quality-regulatory.md](../features/pharma-quality-regulatory.md)

## PostgreSQL Schema & Persistence Contract
All canonical tables use UUIDv7 primary keys, `tenant_id` / `organisation_id` indexed first with RLS, UTC + clinical `effective_at` timestamps, and optimistic `version` locking:
- **`in_process_controls`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`deviations`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`capas`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`change_controls`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`quality_releases`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`stability_studies`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`

## Actions, Queries & Outbox Events
- **Owns:** In-process controls, deviations, CAPA, change control, QP quality release, stability studies, and regulatory submissions.
- **Write Actions:** Explicit transactional command actions (`DB::transaction(...)`) with `Idempotency-Key` deduplication and optimistic `version` verification.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never exposing raw ORM models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits protected entity/correlation references only—zero PHI on general message buses.

## Authorization & Clinical Safety
- **Policy Enforcement:** Server-side RBAC + ABAC (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose of use, consent/legal basis); cross-tenant lookups return `404`.
- **Safety Controls:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
