# Liberu Banking Feature: Domestic, SEPA, SWIFT & P2P Payments

- **Category:** Payments
- **Domain ownership:** FPS/ACH/SEPA Instant/SWIFT rail adapters, instant P2P transfers by @handle/phone/QR, standing orders, payment links, bill splitting, and beneficiary books.
- **Canonical entities:** `payment_transfers, beneficiaries, standing_orders, payment_links, bill_splits, rail_dispatches`
- **API boundary:** `/api/v1/banking/payments`

## Workflow & State Machine
- **Lifecycle states:** `pending -> compliance_hold -> authorized -> dispatched -> settled | reversed | failed`
- **Domain events:** `PaymentInitiated`, `PaymentComplianceCleared`, `PaymentDispatched`, `PaymentSettled`, `PaymentReversed`
- **Core invariants:** Idempotent payment initiation; pre-flight `fraud-aml-compliance` check before rail dispatch; ledger hold placed atomically before external call.

## Acceptance & Verification Gates
- All monetary/asset values use `int64` minor or fixed-scale atomic units (zero floats).
- Every mutation requires `Idempotency-Key`, server-side authorization, and `team_id` scoping.
- Cross-tenant resource access returns `404` without leaking existence.

## Layer Specifications
- [Core](../core/payments-transfers.md) · [API](../api/payments-transfers.md) · [Filament](../filament/payments-transfers.md) · [Livewire](../livewire/payments-transfers.md) · [Inertia React](../react/payments-transfers.md) · [Inertia Vue](../vue/payments-transfers.md) · [Laravel Rust](../laravel-rust/payments-transfers.md) · [Laravel Go](../laravel-go/payments-transfers.md) · [Next.js](../nextjs/payments-transfers.md) · [Nuxt](../nuxt/payments-transfers.md) · [React Native](../react-native/payments-transfers.md) · [Flutter & Dart](../flutter/payments-transfers.md)
