# Liberu Banking Feature: Fractional Shares, ETFs & Commodities

- **Category:** Wealth & Trading
- **Domain ownership:** Brokerage cash & custody sub-accounts, fractional & whole-share market/limit orders, ETFs & commodities (gold/silver), dividends/corporate actions, and portfolio P&L.
- **Canonical entities:** `brokerage_accounts, tradable_instruments, trade_orders, trade_executions, positions, corporate_actions`
- **API boundary:** `/api/v1/banking/trading`
- **Contracts & invariants:** Integrates with external executing broker adapters and settles cash via `double-entry-ledger`. Fractional quantity fixed-point precision (`10^-8`); market-hours & PDT/settlement (T+1/T+2) state tracking; pre-trade buying-power reservation.

## Layer Specifications
- [Core](../core/shares-trading.md) · [API](../api/shares-trading.md) · [Filament](../filament/shares-trading.md) · [Livewire](../livewire/shares-trading.md) · [Inertia React](../react/shares-trading.md) · [Inertia Vue](../vue/shares-trading.md) · [Laravel Rust](../laravel-rust/shares-trading.md) · [Laravel Go](../laravel-go/shares-trading.md) · [Next.js](../nextjs/shares-trading.md) · [Nuxt](../nuxt/shares-trading.md) · [React Native](../react-native/shares-trading.md) · [Flutter & Dart](../flutter/shares-trading.md)
