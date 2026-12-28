# Liberu Health Core: Audit, Provenance & Record Signing

- **Package identifier:** `module-healthcare-audit-provenance`
- **Product family:** Shared Foundation
- **Feature specification:** [features/audit-provenance.md](../features/audit-provenance.md)

## PostgreSQL Schema & Persistence Contract
All canonical tables use UUIDv7 primary keys, `tenant_id` / `organisation_id` indexed first with RLS, UTC + clinical `effective_at` timestamps, and optimistic `version` locking:
- **`audit_events`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`provenance_records`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`record_signatures`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`amendment_history`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`
- **`retention_policies`:** `id` (UUIDv7 PK), `tenant_id` (UUID, indexed 1st), `organisation_id`, `site_id`, `effective_at` (UTC), `version` (int64 optimistic lock), `created_at`, `updated_at`

## Actions, Queries & Outbox Events
- **Owns:** Append-only tamper-evident clinical audit log, record provenance, digital signatures, version history, and amendment reasons.
- **Write Actions:** Explicit transactional command actions (`DB::transaction(...)`) with `Idempotency-Key` deduplication and optimistic `version` verification.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never exposing raw ORM models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits protected entity/correlation references only—zero PHI on general message buses.

## Authorization & Clinical Safety
- **Policy Enforcement:** Server-side RBAC + ABAC (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose of use, consent/legal basis); cross-tenant lookups return `404`.
- **Safety Controls:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
