# Liberu Banking Feature: Membership Plans, Cashback & Rewards

- **Category:** Plans & Perks
- **Domain ownership:** Tiered personal & business plans (Standard, Plus, Premium, Metal, Ultra), plan fee billing, FX/ATM allowance quotas, cashback/RevPoints earn & burn, and partner perks.
- **Canonical entities:** `membership_plans, customer_subscriptions, plan_allowances, reward_points_ledger, perk_entitlements`
- **API boundary:** `/api/v1/banking/plans`
- **Contracts & invariants:** Integrates with `billing` via `BillingSubscriptionContract` and supplies quota/fee rules to `fx-currency-exchange` & `payments-transfers`. Server-side allowance metering per billing cycle; points ledger is append-only double-entry.

## Layer Specifications
- [Core](../core/subscriptions-perks.md) · [API](../api/subscriptions-perks.md) · [Filament](../filament/subscriptions-perks.md) · [Livewire](../livewire/subscriptions-perks.md) · [Inertia React](../react/subscriptions-perks.md) · [Inertia Vue](../vue/subscriptions-perks.md) · [Laravel Rust](../laravel-rust/subscriptions-perks.md) · [Laravel Go](../laravel-go/subscriptions-perks.md) · [Next.js](../nextjs/subscriptions-perks.md) · [Nuxt](../nuxt/subscriptions-perks.md) · [React Native](../react-native/subscriptions-perks.md) · [Flutter & Dart](../flutter/subscriptions-perks.md)
