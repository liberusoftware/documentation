# Liberu Banking Feature: Multi-Currency Accounts, IBANs & Vaults

- **Category:** Core Banking
- **Domain ownership:** Personal, joint, teen/family, and business multi-currency accounts, virtual/local account numbers (IBAN, UK Sort Code, US Routing), Pockets, and interest-bearing Savings Vaults.
- **Canonical entities:** `currency_accounts, account_routing_details, savings_vaults, vault_rules, account_memberships`
- **API boundary:** `/api/v1/banking/accounts`
- **Contracts & invariants:** Uses `double-entry-ledger` for all balance state; never mutates balances directly. One currency per account/vault (`ISO-4217`); IBAN/BBAN checksum validation; round-up & recurring vault rules execute idempotently.

## Layer Specifications
- [Core](../core/multi-currency-accounts.md) · [API](../api/multi-currency-accounts.md) · [Filament](../filament/multi-currency-accounts.md) · [Livewire](../livewire/multi-currency-accounts.md) · [Inertia React](../react/multi-currency-accounts.md) · [Inertia Vue](../vue/multi-currency-accounts.md) · [Laravel Rust](../laravel-rust/multi-currency-accounts.md) · [Laravel Go](../laravel-go/multi-currency-accounts.md) · [Next.js](../nextjs/multi-currency-accounts.md) · [Nuxt](../nuxt/multi-currency-accounts.md) · [React Native](../react-native/multi-currency-accounts.md) · [Flutter & Dart](../flutter/multi-currency-accounts.md)
