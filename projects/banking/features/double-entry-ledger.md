# Liberu Banking Feature: Core Double-Entry Ledger & Balances

- **Category:** Core Banking
- **Domain ownership:** Immutable append-only double-entry general & sub-ledger, available vs pending-hold vs settled balances, idempotent journal posting, and end-of-day reconciliation.
- **Canonical entities:** `ledger_accounts, ledger_journals, ledger_entries, balance_holds, reconciliation_batches`
- **API boundary:** `/api/v1/banking/ledger`
- **Contracts & invariants:** Authoritative system of record for all fiat, crypto, and brokerage cash movements via `LedgerPostingContract`. Every journal sums to zero per currency/asset (`sum(debits) == sum(credits)`); `int64` minor/atomic units only; `Idempotency-Key` required on all postings.

## Layer Specifications
- [Core](../core/double-entry-ledger.md) · [API](../api/double-entry-ledger.md) · [Filament](../filament/double-entry-ledger.md) · [Livewire](../livewire/double-entry-ledger.md) · [Inertia React](../react/double-entry-ledger.md) · [Inertia Vue](../vue/double-entry-ledger.md) · [Laravel Rust](../laravel-rust/double-entry-ledger.md) · [Laravel Go](../laravel-go/double-entry-ledger.md) · [Next.js](../nextjs/double-entry-ledger.md) · [Nuxt](../nuxt/double-entry-ledger.md) · [React Native](../react-native/double-entry-ledger.md) · [Flutter & Dart](../flutter/double-entry-ledger.md)
