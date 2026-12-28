# Liberu Banking Core: Real-Time FX & Multi-Currency Exchange

- **Package identifier:** `module-banking-fx-currency-exchange`
- **Category:** FX & Treasury
- **Feature spec:** [features/fx-currency-exchange.md](../features/fx-currency-exchange.md)

## Domain & Persistence Contract
- **Owns:** Real-time FX rate feeds, quote locking with TTL, interbank-style conversion, plan-based fee/markup tiers, weekend FX surcharges, and auto-convert limit/stop orders.
- **Entities / Tables:** `fx_rate_ticks, fx_quotes, fx_orders, fx_conversions, fx_fee_schedules` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Consumes `double-entry-ledger` (`LedgerPostingContract`) and `subscriptions-perks` plan tier entitlements. Atomic quote-to-settlement within quote TTL; deterministic rounding with fee/spread recorded as separate ledger lines.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
