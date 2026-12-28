# Liberu Banking Core: Multi-Brand Tenancy, Licensing Boundary & Audit

- **Package identifier:** `module-banking-platform-tenancy-audit`
- **Category:** Governance
- **Feature spec:** [features/platform-tenancy-audit.md](../features/platform-tenancy-audit.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`banking_tenants`:** `id (UUIDv7 PK), slug, brand_name, default_currency, status, created_at`
- **`jurisdiction_configs`:** `id, team_id, country_code, crypto_enabled, shares_enabled, credit_enabled, license_entity_name, license_ref`
- **`regulatory_disclaimers`:** `id, team_id, surface (web|mobile|desktop), locale, markdown_body, version, effective_from`
- **`immutable_audit_logs`:** `id, team_id, actor_id, action, target_type, target_id, prev_hash (sha256), entry_hash (sha256), recorded_at`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `JurisdictionConfigUpdated`, `RegulatoryDisclaimerPublished`, `AuditChainVerified`.

## Invariants & Authorization
- **Domain Rules:** `team_id` / `tenant_id` indexed first on every table; cross-tenant lookups return `404`; append-only SHA-256 hash-chained audit log.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
