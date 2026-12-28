# Liberu Banking Core: Core Double-Entry Ledger & Balances

- **Package identifier:** `module-banking-double-entry-ledger`
- **Category:** Core Banking
- **Feature spec:** [features/double-entry-ledger.md](../features/double-entry-ledger.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`ledger_accounts`:** `id (UUIDv7 PK), team_id (indexed 1st), asset_code (ISO-4217|CRYPTO|SYMBOL), scale (int16), account_class (asset|liability|equity|revenue|expense), available_units (int64), pending_units (int64), version`
- **`ledger_journals`:** `id, team_id, idempotency_key (unique per team_id), reference_type, reference_id, posted_at, description`
- **`ledger_entries`:** `id, team_id, journal_id (FK), ledger_account_id (FK), direction (debit|credit), amount_units (int64 > 0), asset_code, balance_after_units (int64)`
- **`balance_holds`:** `id, team_id, ledger_account_id (FK), amount_units (int64), reason (card_auth|fx_order|withdrawal), status (active|captured|released|expired), expires_at`
- **`reconciliation_batches`:** `id, team_id, rail_partner, settlement_date, expected_units (int64), actual_units (int64), variance_units (int64), status`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `LedgerJournalPosted`, `BalanceHoldPlaced`, `BalanceHoldCaptured`, `ReconciliationVarianceDetected`.

## Invariants & Authorization
- **Domain Rules:** Every journal sums to zero per currency/asset (`sum(debits) == sum(credits)`); `int64` minor/atomic units only; `Idempotency-Key` required on all postings; zero updates/deletes on `ledger_entries`.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
