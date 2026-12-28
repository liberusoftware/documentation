# Liberu Banking Core: Fraud Detection, AML & Regulatory Hooks

- **Package identifier:** `module-banking-fraud-aml-compliance`
- **Category:** Risk & Compliance
- **Feature spec:** [features/fraud-aml-compliance.md](../features/fraud-aml-compliance.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`risk_rules`:** `id, team_id, rule_code, target_domain (payment|card|crypto|fx), condition_ast (jsonb), action (allow|step_up|hold|block), active`
- **`fraud_alerts`:** `id, team_id, subject_type, subject_id, risk_score (0..1000), triggered_rules (jsonb), status (open|escalated|cleared|confirmed_fraud)`
- **`aml_cases`:** `id, team_id, customer_id, priority (low|medium|high|critical), assigned_to, status (open|investigating|sar_filed|closed)`
- **`compliance_holds`:** `id, team_id, target_type, target_id, reason_code, placed_at, released_at, released_by`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `FraudAlertRaised`, `ComplianceHoldPlaced`, `ComplianceHoldReleased`, `SarCaseEscalated`.

## Invariants & Authorization
- **Domain Rules:** Fail-closed on high-risk holds; immutable case decision trail; technology-only provider hooks (production operators supply licensed compliance registrations).
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
