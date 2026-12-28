# Liberu Banking Feature: Fractional Shares, ETFs & Commodities

- **Category:** Wealth & Trading
- **Domain ownership:** Brokerage cash & custody sub-accounts, fractional & whole-share market/limit orders, ETFs & commodities (gold/silver), dividends/corporate actions, and portfolio P&L.
- **Canonical entities:** `brokerage_accounts, tradable_instruments, trade_orders, trade_executions, positions, corporate_actions`
- **API boundary:** `/api/v1/banking/trading`

## Workflow & State Machine
- **Lifecycle states:** `pending -> buying_power_reserved -> routed -> filled | cancelled | rejected`
- **Domain events:** `BrokerageOrderRouted`, `TradeExecuted`, `DividendCredited`, `PositionUpdated`
- **Core invariants:** Fractional quantity fixed-point precision (`10^-8`); pre-trade buying-power reservation via `double-entry-ledger`; market-hours & settlement-date tracking.

## Acceptance & Verification Gates
- All monetary/asset values use `int64` minor or fixed-scale atomic units (zero floats).
- Every mutation requires `Idempotency-Key`, server-side authorization, and `team_id` scoping.
- Cross-tenant resource access returns `404` without leaking existence.

## Layer Specifications
- [Core](../core/shares-trading.md) · [API](../api/shares-trading.md) · [Filament](../filament/shares-trading.md) · [Livewire](../livewire/shares-trading.md) · [Inertia React](../react/shares-trading.md) · [Inertia Vue](../vue/shares-trading.md) · [Laravel Rust](../laravel-rust/shares-trading.md) · [Laravel Go](../laravel-go/shares-trading.md) · [Next.js](../nextjs/shares-trading.md) · [Nuxt](../nuxt/shares-trading.md) · [React Native](../react-native/shares-trading.md) · [Flutter & Dart](../flutter/shares-trading.md)
