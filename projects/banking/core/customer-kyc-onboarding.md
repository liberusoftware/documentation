# Liberu Banking Core: Customer Identity, KYC/KYB & Onboarding

- **Package identifier:** `module-banking-customer-kyc-onboarding`
- **Category:** Identity & Onboarding
- **Feature spec:** [features/customer-kyc-onboarding.md](../features/customer-kyc-onboarding.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`banking_customers`:** `id (UUIDv7 PK), team_id (UUID, indexed 1st), user_id, customer_type (personal|business), kyc_tier (0..3), status (pending|verified|restricted|closed), jurisdiction_code (ISO-3166-1), version`
- **`kyc_verifications`:** `id, team_id, customer_id (FK), provider_key, provider_ref, check_type (id_doc|liveness|address), status (initiated|pending_review|approved|rejected), risk_score, verified_at, expires_at`
- **`kyb_entities`:** `id, team_id, customer_id (FK), legal_name, registration_number, tax_id, country_code, incorporation_date, status`
- **`beneficial_owners`:** `id, team_id, kyb_entity_id (FK), full_name, ownership_bps (0..10000), control_type, kyc_status`
- **`screening_checks`:** `id, team_id, customer_id (FK), list_source (sanctions|pep|adverse_media), match_status (clear|potential_match|confirmed), reviewed_by, reviewed_at`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `CustomerOnboardingStarted`, `KycVerificationCompleted`, `KycTierUpgraded`, `SanctionsMatchFlagged`.

## Invariants & Authorization
- **Domain Rules:** No fiat, crypto, or brokerage account activation without verified KYC/KYB tier; PII encrypted at rest; provider-agnostic adapter interfaces; production operators supply licensed KYC/AML providers.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
