# Liberu Banking Core: Real-Time FX & Multi-Currency Exchange

- **Package identifier:** `module-banking-fx-currency-exchange`
- **Category:** FX & Treasury
- **Feature spec:** [features/fx-currency-exchange.md](../features/fx-currency-exchange.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`fx_rate_ticks`:** `id, pair (e.g. GBPUSD), bid_scaled (int64), ask_scaled (int64), mid_scaled (int64), scale (8), provider, quoted_at`
- **`fx_quotes`:** `id, team_id, customer_id, sell_currency, buy_currency, sell_minor (int64), buy_minor (int64), fee_minor (int64), rate_scaled (int64), expires_at, status (open|executed|expired)`
- **`fx_orders`:** `id, team_id, customer_id, order_type (limit|stop), sell_currency, buy_currency, sell_minor (int64), target_rate_scaled (int64), status (active|filled|cancelled)`
- **`fx_conversions`:** `id, team_id, quote_id (FK), ledger_journal_id (FK), executed_at, weekend_surcharge_bps`
- **`fx_fee_schedules`:** `id, team_id, plan_tier, monthly_free_limit_minor (int64), markup_bps, weekend_bps`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `FxQuoteLocked`, `FxConversionSettled`, `FxLimitOrderTriggered`.

## Invariants & Authorization
- **Domain Rules:** Atomic quote-to-settlement within quote TTL; deterministic rounding with fee/spread recorded as separate ledger lines; consumes `subscriptions-perks` allowance.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
