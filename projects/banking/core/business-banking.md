# Liberu Banking Core: Business Banking, Expenses & Treasury

- **Package identifier:** `module-banking-business-banking`
- **Category:** Business Banking
- **Feature spec:** [features/business-banking.md](../features/business-banking.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`business_profiles`:** `id, team_id, kyb_entity_id (FK), trading_name, default_currency, accounting_sync_enabled`
- **`approval_policies`:** `id, team_id, business_id (FK), min_amount_minor (int64), required_approvals (int16), allowed_roles (jsonb)`
- **`approval_requests`:** `id, team_id, policy_id (FK), subject_type, subject_id, status (pending|approved|rejected), approvals_count`
- **`team_expenses`:** `id, team_id, card_auth_id, user_id, receipt_media_id, tax_rate_bps, accounting_code, status (draft|submitted|approved|exported)`
- **`bulk_payout_batches`:** `id, team_id, business_id (FK), total_minor (int64), item_count, status (uploaded|validated|awaiting_approval|executing|completed)`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `ApprovalPolicyTriggered`, `ApprovalDecisionRecorded`, `ExpenseApproved`, `BulkPayoutBatchCompleted`.

## Invariants & Authorization
- **Domain Rules:** Maker-checker dual approval enforced server-side above configurable thresholds; strict role & spend-limit isolation per team member; exports via `AccountingJournalContract`.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
