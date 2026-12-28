# Liberu Banking Feature: Open Banking (PSD2 AIS/PIS) & Webhooks

- **Category:** Open Banking
- **Domain ownership:** FAPI/OAuth2 consent management, Account Information Service (AIS) read APIs, Payment Initiation Service (PIS) flows, TPP registry hooks, and signed outbound webhooks.
- **Canonical entities:** `tpp_clients, open_banking_consents, ais_access_logs, pis_initiations, webhook_subscriptions`
- **API boundary:** `/api/v1/banking/open-banking`
- **Contracts & invariants:** Exposes scoped read/write facades over `multi-currency-accounts` and `payments-transfers` with explicit user consent. 90-day consent expiry & instant revocation; HMAC/mTLS signed webhooks; strict scope minimization.

## Layer Specifications
- [Core](../core/open-banking-api.md) · [API](../api/open-banking-api.md) · [Filament](../filament/open-banking-api.md) · [Livewire](../livewire/open-banking-api.md) · [Inertia React](../react/open-banking-api.md) · [Inertia Vue](../vue/open-banking-api.md) · [Laravel Rust](../laravel-rust/open-banking-api.md) · [Laravel Go](../laravel-go/open-banking-api.md) · [Next.js](../nextjs/open-banking-api.md) · [Nuxt](../nuxt/open-banking-api.md) · [React Native](../react-native/open-banking-api.md) · [Flutter & Dart](../flutter/open-banking-api.md)
