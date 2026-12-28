# Liberu Banking Feature: Domestic, SEPA, SWIFT & P2P Payments

- **Category:** Payments
- **Domain ownership:** FPS/ACH/SEPA Instant/SWIFT rail adapters, instant P2P transfers by @handle/phone/QR, standing orders, payment links, bill splitting, and beneficiary books.
- **Canonical entities:** `payment_transfers, beneficiaries, standing_orders, payment_links, bill_splits, rail_dispatches`
- **API boundary:** `/api/v1/banking/payments`
- **Contracts & invariants:** Posts holds/settlements via `double-entry-ledger`; triggers `fraud-aml-compliance` pre-execution screening. Idempotent payment initiation; pre-flight AML/velocity check before rail dispatch; deterministic state machine (`pending -> authorized -> settled | reversed | failed`).

## Layer Specifications
- [Core](../core/payments-transfers.md) · [API](../api/payments-transfers.md) · [Filament](../filament/payments-transfers.md) · [Livewire](../livewire/payments-transfers.md) · [Inertia React](../react/payments-transfers.md) · [Inertia Vue](../vue/payments-transfers.md) · [Laravel Rust](../laravel-rust/payments-transfers.md) · [Laravel Go](../laravel-go/payments-transfers.md) · [Next.js](../nextjs/payments-transfers.md) · [Nuxt](../nuxt/payments-transfers.md) · [React Native](../react-native/payments-transfers.md) · [Flutter & Dart](../flutter/payments-transfers.md)
