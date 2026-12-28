# Liberu Banking Feature: Crypto Wallet, Spot Exchange & Staking

- **Category:** Crypto & Digital Assets
- **Domain ownership:** Custodial multi-asset crypto wallets, spot buy/sell/swap execution, limit & recurring DCA orders, staking/yield vaults, cost-basis tax lots, and Travel Rule metadata hooks.
- **Canonical entities:** `crypto_wallets, crypto_orders, crypto_trades, staking_positions, crypto_tax_lots, travel_rule_payloads`
- **API boundary:** `/api/v1/banking/crypto`
- **Contracts & invariants:** Settles fiat leg via `double-entry-ledger` and delegates custody/signing to pluggable MPC/custodian adapters. Atomic integer satoshi/wei/lamport units (`int64` / `numeric` fixed-scale); no negative wallet balances; explicit risk-disclosure acknowledgment per jurisdiction.

## Layer Specifications
- [Core](../core/crypto-exchange.md) · [API](../api/crypto-exchange.md) · [Filament](../filament/crypto-exchange.md) · [Livewire](../livewire/crypto-exchange.md) · [Inertia React](../react/crypto-exchange.md) · [Inertia Vue](../vue/crypto-exchange.md) · [Laravel Rust](../laravel-rust/crypto-exchange.md) · [Laravel Go](../laravel-go/crypto-exchange.md) · [Next.js](../nextjs/crypto-exchange.md) · [Nuxt](../nuxt/crypto-exchange.md) · [React Native](../react-native/crypto-exchange.md) · [Flutter & Dart](../flutter/crypto-exchange.md)
