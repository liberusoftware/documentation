# Liberu Banking Feature: Real-Time FX & Multi-Currency Exchange

- **Category:** FX & Treasury
- **Domain ownership:** Real-time FX rate feeds, quote locking with TTL, interbank-style conversion, plan-based fee/markup tiers, weekend FX surcharges, and auto-convert limit/stop orders.
- **Canonical entities:** `fx_rate_ticks, fx_quotes, fx_orders, fx_conversions, fx_fee_schedules`
- **API boundary:** `/api/v1/banking/fx`

## Workflow & State Machine
- **Lifecycle states:** `quote: open -> executed | expired; limit_order: active -> filled | cancelled`
- **Domain events:** `FxQuoteLocked`, `FxConversionSettled`, `FxLimitOrderTriggered`
- **Core invariants:** Atomic quote-to-settlement within quote TTL; deterministic rounding with fee/spread recorded as separate ledger lines; consumes `subscriptions-perks` allowance.

## Acceptance & Verification Gates
- All monetary/asset values use `int64` minor or fixed-scale atomic units (zero floats).
- Every mutation requires `Idempotency-Key`, server-side authorization, and `team_id` scoping.
- Cross-tenant resource access returns `404` without leaking existence.

## Layer Specifications
- [Core](../core/fx-currency-exchange.md) · [API](../api/fx-currency-exchange.md) · [Filament](../filament/fx-currency-exchange.md) · [Livewire](../livewire/fx-currency-exchange.md) · [Inertia React](../react/fx-currency-exchange.md) · [Inertia Vue](../vue/fx-currency-exchange.md) · [Laravel Rust](../laravel-rust/fx-currency-exchange.md) · [Laravel Go](../laravel-go/fx-currency-exchange.md) · [Next.js](../nextjs/fx-currency-exchange.md) · [Nuxt](../nuxt/fx-currency-exchange.md) · [React Native](../react-native/fx-currency-exchange.md) · [Flutter & Dart](../flutter/fx-currency-exchange.md)
