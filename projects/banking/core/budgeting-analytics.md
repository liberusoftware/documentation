# Liberu Banking Core: Spend Analytics, Budgets & Net Worth

- **Package identifier:** `module-banking-budgeting-analytics`
- **Category:** Insights & PFM
- **Feature spec:** [features/budgeting-analytics.md](../features/budgeting-analytics.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`spend_categories`:** `id, code, name, icon, parent_id, mcc_mappings (jsonb)`
- **`category_budgets`:** `id, team_id, customer_id, category_id (FK), month_ym, limit_minor (int64), spent_minor (int64), currency`
- **`recurring_subscriptions`:** `id, team_id, customer_id, merchant_name, avg_amount_minor (int64), cadence_days, next_expected_at, status`
- **`net_worth_snapshots`:** `id, team_id, customer_id, snapshot_date, fiat_minor (int64), crypto_minor (int64), shares_minor (int64), liabilities_minor (int64), base_currency`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `BudgetThresholdReached`, `RecurringChargeDetected`, `NetWorthSnapshotRecorded`.

## Invariants & Authorization
- **Domain Rules:** Zero write access to ledger tables; tenant-scoped projections only; PII/merchant details scrubbed from telemetry.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
