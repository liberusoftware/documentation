# Liberu Banking Feature: Business Banking, Expenses & Treasury

- **Category:** Business Banking
- **Domain ownership:** Multi-user business accounts, dual-control payment approvals, corporate team cards, receipt OCR/expense categorization, bulk CSV/API payouts, and merchant payment links.
- **Canonical entities:** `business_profiles, approval_policies, approval_requests, team_expenses, bulk_payout_batches, merchant_links`
- **API boundary:** `/api/v1/banking/business`
- **Contracts & invariants:** Bridges to Liberu Accounting via `AccountingJournalContract` and Billing via `BillingInvoiceContract`. Maker-checker dual approval enforced server-side above configurable thresholds; strict role & spend-limit isolation per team member.

## Layer Specifications
- [Core](../core/business-banking.md) · [API](../api/business-banking.md) · [Filament](../filament/business-banking.md) · [Livewire](../livewire/business-banking.md) · [Inertia React](../react/business-banking.md) · [Inertia Vue](../vue/business-banking.md) · [Laravel Rust](../laravel-rust/business-banking.md) · [Laravel Go](../laravel-go/business-banking.md) · [Next.js](../nextjs/business-banking.md) · [Nuxt](../nuxt/business-banking.md) · [React Native](../react-native/business-banking.md) · [Flutter & Dart](../flutter/business-banking.md)
