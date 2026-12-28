# Liberu Banking Feature: Business Banking, Expenses & Treasury

- **Category:** Business Banking
- **Domain ownership:** Multi-user business accounts, dual-control payment approvals, corporate team cards, receipt OCR/expense categorization, bulk CSV/API payouts, and merchant payment links.
- **Canonical entities:** `business_profiles, approval_policies, approval_requests, team_expenses, bulk_payout_batches, merchant_links`
- **API boundary:** `/api/v1/banking/business`

## Workflow & State Machine
- **Lifecycle states:** `approval: pending -> approved | rejected; payout_batch: uploaded -> validated -> executing -> completed`
- **Domain events:** `ApprovalPolicyTriggered`, `ApprovalDecisionRecorded`, `ExpenseApproved`, `BulkPayoutBatchCompleted`
- **Core invariants:** Maker-checker dual approval enforced server-side above configurable thresholds; strict role & spend-limit isolation per team member; exports via `AccountingJournalContract`.

## Acceptance & Verification Gates
- All monetary/asset values use `int64` minor or fixed-scale atomic units (zero floats).
- Every mutation requires `Idempotency-Key`, server-side authorization, and `team_id` scoping.
- Cross-tenant resource access returns `404` without leaking existence.

## Layer Specifications
- [Core](../core/business-banking.md) · [API](../api/business-banking.md) · [Filament](../filament/business-banking.md) · [Livewire](../livewire/business-banking.md) · [Inertia React](../react/business-banking.md) · [Inertia Vue](../vue/business-banking.md) · [Laravel Rust](../laravel-rust/business-banking.md) · [Laravel Go](../laravel-go/business-banking.md) · [Next.js](../nextjs/business-banking.md) · [Nuxt](../nuxt/business-banking.md) · [React Native](../react-native/business-banking.md) · [Flutter & Dart](../flutter/business-banking.md)
