# Liberu Banking Core: Fractional Shares, ETFs & Commodities

- **Package identifier:** `module-banking-shares-trading`
- **Category:** Wealth & Trading
- **Feature spec:** [features/shares-trading.md](../features/shares-trading.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`brokerage_accounts`:** `id, team_id, customer_id, account_number, settlement_currency, cash_ledger_account_id, broker_partner_ref, status`
- **`tradable_instruments`:** `id, symbol, isin, asset_class (equity|etf|commodity), exchange_mic, fractional_enabled, trading_status`
- **`trade_orders`:** `id, team_id, brokerage_account_id (FK), instrument_id (FK), side (buy|sell), order_type (market|limit), qty_scaled (int64, 10^-8), notional_minor (int64), status, idempotency_key`
- **`trade_executions`:** `id, team_id, order_id (FK), fill_qty_scaled (int64), fill_price_scaled (int64), settlement_date (T+1|T+2), venue_exec_id`
- **`positions`:** `id, team_id, brokerage_account_id (FK), instrument_id (FK), qty_scaled (int64), avg_cost_scaled (int64), unrealized_pnl_minor (int64)`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `BrokerageOrderRouted`, `TradeExecuted`, `DividendCredited`, `PositionUpdated`.

## Invariants & Authorization
- **Domain Rules:** Fractional quantity fixed-point precision (`10^-8`); pre-trade buying-power reservation via `double-entry-ledger`; market-hours & settlement-date tracking.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
