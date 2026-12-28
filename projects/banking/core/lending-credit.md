# Liberu Banking Core: Personal Credit, Overdrafts & BNPL

- **Package identifier:** `module-banking-lending-credit`
- **Category:** Credit & Lending
- **Feature spec:** [features/lending-credit.md](../features/lending-credit.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`credit_applications`:** `id, team_id, customer_id, product_type (overdraft|loan|bnpl), requested_minor (int64), currency, bureau_score_ref, decision (pending|approved|declined)`
- **`credit_facilities`:** `id, team_id, customer_id, principal_minor (int64), outstanding_minor (int64), apr_bps, term_months, status (active|paid_off|delinquent|defaulted)`
- **`loan_schedules`:** `id, team_id, facility_id (FK), installment_no, due_date, principal_minor (int64), interest_minor (int64), status (scheduled|paid|overdue)`
- **`bnpl_plans`:** `id, team_id, card_auth_id, total_minor (int64), installment_count, next_due_date, status`
- **`repayments`:** `id, team_id, facility_id (FK), amount_minor (int64), ledger_journal_id, paid_at`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `CreditFacilityApproved`, `LoanDisbursed`, `InterestAccrued`, `RepaymentSettled`, `FacilityDelinquent`.

## Invariants & Authorization
- **Domain Rules:** Deterministic amortization schedules in `int64` minor units; daily interest accrual idempotency; explicit APR/total-cost disclosure before acceptance.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
