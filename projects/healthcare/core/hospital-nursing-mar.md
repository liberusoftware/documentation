# Liberu Health Core: Nursing Observations & eMAR

- **Package identifier:** `module-healthcare-hospital-nursing-mar`
- **Product family:** Liberu Hospital
- **Feature specification:** [features/hospital-nursing-mar.md](../features/hospital-nursing-mar.md)

## PostgreSQL Schema & Persistence Contract
All canonical tables use UUIDv7 primary keys, `tenant_id` / `organisation_id` indexed first with RLS, UTC + clinical `effective_at` timestamps, and optimistic `version` locking:
- **`nursing_observations`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`early_warning_scores`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`medication_administrations`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`mar_schedules`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`

## Actions, Queries & Outbox Events
- **Owns:** Inpatient nursing observations (NEWS2), care rounding, and electronic Medication Administration Record (eMAR).
- **Write Actions:** Explicit transactional command actions (`DB::transaction(...)`) with `Idempotency-Key` deduplication and optimistic `version` verification.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never exposing raw ORM models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits protected entity/correlation references only—zero PHI on general message buses.

## Authorization & Clinical Safety
- **Policy Enforcement:** Server-side RBAC + ABAC (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose of use, consent/legal basis); cross-tenant lookups return `404`.
- **Safety Controls:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
