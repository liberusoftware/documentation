# Liberu Banking Core: Fractional Shares, ETFs & Commodities

- **Package identifier:** `module-banking-shares-trading`
- **Category:** Wealth & Trading
- **Feature spec:** [features/shares-trading.md](../features/shares-trading.md)

## Domain & Persistence Contract
- **Owns:** Brokerage cash & custody sub-accounts, fractional & whole-share market/limit orders, ETFs & commodities (gold/silver), dividends/corporate actions, and portfolio P&L.
- **Entities / Tables:** `brokerage_accounts, tradable_instruments, trade_orders, trade_executions, positions, corporate_actions` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Integrates with external executing broker adapters and settles cash via `double-entry-ledger`. Fractional quantity fixed-point precision (`10^-8`); market-hours & PDT/settlement (T+1/T+2) state tracking; pre-trade buying-power reservation.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
