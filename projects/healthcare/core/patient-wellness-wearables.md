# Liberu Health Core: Patient Wellness, Heart Rate & Wearable Telemetry

- **Package identifier:** `module-healthcare-patient-wellness-wearables`
- **Product family:** Liberu Patient & General Health
- **Feature specification:** [features/patient-wellness-wearables.md](../features/patient-wellness-wearables.md)

## PostgreSQL Schema & Persistence Contract
All canonical tables use UUIDv7 primary keys, `tenant_id` / `organisation_id` indexed first with RLS, UTC + clinical `effective_at` timestamps, and optimistic `version` locking:
- **`wellness_logs`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`heart_rate_series`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`exercise_sessions`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`recovery_hr_measurements`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`wearable_connections`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`adherence_prompts`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`adherence_logs`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`

## Actions, Queries & Outbox Events
- **Owns:** Daily patient-logged wellness, resting/active/exercise/post-exercise recovery heart rate tracking, wearable/HealthKit/Health Connect ingestion, home vitals (BP, glucose, SpO2, weight), and medication adherence/refill prompts.
- **Write Actions:** Explicit transactional command actions (`DB::transaction(...)`) with `Idempotency-Key` deduplication and optimistic `version` verification.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never exposing raw ORM models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits protected entity/correlation references only—zero PHI on general message buses.

## Authorization & Clinical Safety
- **Policy Enforcement:** Server-side RBAC + ABAC (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose of use, consent/legal basis); cross-tenant lookups return `404`.
- **Safety Controls:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
