# Liberu Banking Feature: Spend Analytics, Budgets & Net Worth

- **Category:** Insights & PFM
- **Domain ownership:** Automated MCC/merchant categorization, monthly category budgets & alerts, recurring subscription detection, cashflow forecasting, and unified fiat + crypto + shares net worth.
- **Canonical entities:** `spend_categories, category_budgets, merchant_enrichments, recurring_subscriptions, net_worth_snapshots`
- **API boundary:** `/api/v1/banking/analytics`
- **Contracts & invariants:** Read-only consumer of `double-entry-ledger`, `cards-issuing`, `crypto-exchange`, and `shares-trading` events. Zero write access to ledger tables; tenant-scoped projections only.

## Layer Specifications
- [Core](../core/budgeting-analytics.md) · [API](../api/budgeting-analytics.md) · [Filament](../filament/budgeting-analytics.md) · [Livewire](../livewire/budgeting-analytics.md) · [Inertia React](../react/budgeting-analytics.md) · [Inertia Vue](../vue/budgeting-analytics.md) · [Laravel Rust](../laravel-rust/budgeting-analytics.md) · [Laravel Go](../laravel-go/budgeting-analytics.md) · [Next.js](../nextjs/budgeting-analytics.md) · [Nuxt](../nuxt/budgeting-analytics.md) · [React Native](../react-native/budgeting-analytics.md) · [Flutter & Dart](../flutter/budgeting-analytics.md)
