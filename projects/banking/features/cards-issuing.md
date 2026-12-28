# Liberu Banking Feature: Physical, Virtual & Disposable Cards

- **Category:** Cards
- **Domain ownership:** Card issuing lifecycle (physical, virtual, single-use disposable), Apple/Google Pay provisioning hooks, freeze/unfreeze, PIN/CVV controls, and velocity/MCC/geo rules.
- **Canonical entities:** `issued_cards, card_controls, card_authorizations, wallet_tokens, card_shipments`
- **API boundary:** `/api/v1/banking/cards`
- **Contracts & invariants:** Bridges card-processor webhook authorizations to `double-entry-ledger` holds and `fraud-aml-compliance` scoring. Single-use disposable cards auto-rotate immediately after first clearing; PAN/CVV never stored in plaintext (tokenized vault references only).

## Layer Specifications
- [Core](../core/cards-issuing.md) · [API](../api/cards-issuing.md) · [Filament](../filament/cards-issuing.md) · [Livewire](../livewire/cards-issuing.md) · [Inertia React](../react/cards-issuing.md) · [Inertia Vue](../vue/cards-issuing.md) · [Laravel Rust](../laravel-rust/cards-issuing.md) · [Laravel Go](../laravel-go/cards-issuing.md) · [Next.js](../nextjs/cards-issuing.md) · [Nuxt](../nuxt/cards-issuing.md) · [React Native](../react-native/cards-issuing.md) · [Flutter & Dart](../flutter/cards-issuing.md)
