# Liberu Banking Feature: Membership Plans, Cashback & Rewards

- **Category:** Plans & Perks
- **Domain ownership:** Tiered personal & business plans (Standard, Plus, Premium, Metal, Ultra), plan fee billing, FX/ATM allowance quotas, cashback/RevPoints earn & burn, and partner perks.
- **Canonical entities:** `membership_plans, customer_subscriptions, plan_allowances, reward_points_ledger, perk_entitlements`
- **API boundary:** `/api/v1/banking/plans`

## Workflow & State Machine
- **Lifecycle states:** `active -> past_due -> cancelled; points_ledger: append-only`
- **Domain events:** `PlanSubscribed`, `PlanUpgraded`, `AllowanceQuotaExceeded`, `RewardPointsCredited`
- **Core invariants:** Server-side allowance metering per billing cycle; points ledger is append-only; syncs billing via `BillingSubscriptionContract`.

## Acceptance & Verification Gates
- All monetary/asset values use `int64` minor or fixed-scale atomic units (zero floats).
- Every mutation requires `Idempotency-Key`, server-side authorization, and `team_id` scoping.
- Cross-tenant resource access returns `404` without leaking existence.

## Layer Specifications
- [Core](../core/subscriptions-perks.md) · [API](../api/subscriptions-perks.md) · [Filament](../filament/subscriptions-perks.md) · [Livewire](../livewire/subscriptions-perks.md) · [Inertia React](../react/subscriptions-perks.md) · [Inertia Vue](../vue/subscriptions-perks.md) · [Laravel Rust](../laravel-rust/subscriptions-perks.md) · [Laravel Go](../laravel-go/subscriptions-perks.md) · [Next.js](../nextjs/subscriptions-perks.md) · [Nuxt](../nuxt/subscriptions-perks.md) · [React Native](../react-native/subscriptions-perks.md) · [Flutter & Dart](../flutter/subscriptions-perks.md)
