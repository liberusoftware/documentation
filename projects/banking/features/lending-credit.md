# Liberu Banking Feature: Personal Credit, Overdrafts & BNPL

- **Category:** Credit & Lending
- **Domain ownership:** Creditworthiness adapter hooks, account overdrafts, personal installment loans, Pay-in-3/BNPL plans, APR/interest accrual schedules, and repayment automation.
- **Canonical entities:** `credit_applications, credit_facilities, overdraft_limits, loan_schedules, bnpl_plans, repayments`
- **API boundary:** `/api/v1/banking/credit`
- **Contracts & invariants:** Disburses and collects via `double-entry-ledger`; reports delinquency states to `fraud-aml-compliance`. Deterministic amortization schedules in `int64` minor units; daily interest accrual idempotency; explicit APR/total-cost disclosure before acceptance.

## Layer Specifications
- [Core](../core/lending-credit.md) · [API](../api/lending-credit.md) · [Filament](../filament/lending-credit.md) · [Livewire](../livewire/lending-credit.md) · [Inertia React](../react/lending-credit.md) · [Inertia Vue](../vue/lending-credit.md) · [Laravel Rust](../laravel-rust/lending-credit.md) · [Laravel Go](../laravel-go/lending-credit.md) · [Next.js](../nextjs/lending-credit.md) · [Nuxt](../nuxt/lending-credit.md) · [React Native](../react-native/lending-credit.md) · [Flutter & Dart](../flutter/lending-credit.md)
