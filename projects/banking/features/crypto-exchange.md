# Liberu Banking Feature: Crypto Wallet, Spot Exchange & Staking

- **Category:** Crypto & Digital Assets
- **Domain ownership:** Custodial multi-asset crypto wallets, spot buy/sell/swap execution, limit & recurring DCA orders, staking/yield vaults, cost-basis tax lots, and Travel Rule metadata hooks.
- **Canonical entities:** `crypto_wallets, crypto_orders, crypto_trades, staking_positions, crypto_tax_lots, travel_rule_payloads`
- **API boundary:** `/api/v1/banking/crypto`

## Workflow & State Machine
- **Lifecycle states:** `order: pending -> reserved -> filled | partially_filled | cancelled | rejected`
- **Domain events:** `CryptoOrderPlaced`, `CryptoTradeSettled`, `CryptoStakingStarted`, `TravelRulePayloadAttached`
- **Core invariants:** Atomic integer satoshi/wei/lamport units (`int64` fixed-scale); no negative balances; explicit jurisdiction risk disclosure required before first trade.

## Acceptance & Verification Gates
- All monetary/asset values use `int64` minor or fixed-scale atomic units (zero floats).
- Every mutation requires `Idempotency-Key`, server-side authorization, and `team_id` scoping.
- Cross-tenant resource access returns `404` without leaking existence.

## Layer Specifications
- [Core](../core/crypto-exchange.md) · [API](../api/crypto-exchange.md) · [Filament](../filament/crypto-exchange.md) · [Livewire](../livewire/crypto-exchange.md) · [Inertia React](../react/crypto-exchange.md) · [Inertia Vue](../vue/crypto-exchange.md) · [Laravel Rust](../laravel-rust/crypto-exchange.md) · [Laravel Go](../laravel-go/crypto-exchange.md) · [Next.js](../nextjs/crypto-exchange.md) · [Nuxt](../nuxt/crypto-exchange.md) · [React Native](../react-native/crypto-exchange.md) · [Flutter & Dart](../flutter/crypto-exchange.md)
