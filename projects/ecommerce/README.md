# Ecommerce — Developer Documentation

**API backend:** [`project-ecommerce-laravel-api`](https://github.com/liberusoftware/project-ecommerce-laravel-api) is being introduced as this product’s shared Laravel backend for Next.js, Nuxt, Flutter, React Native and Dart mobile/desktop clients. See [backend ownership and integration](../../guides/LARAVEL-API-BACKENDS.md).

**Scope:** Ecommerce modules

**Go & Rust full-stack backends:** `project-ecommerce-laravel-go` ([Laravel Go standard](../../standards/LARAVEL-GO.md) · [wayfinder](../wayfinders/laravel-go.md) · [modules](../../modules/laravel-go/README.md)) and `project-ecommerce-laravel-rust` ([Laravel Rust standard](../../standards/LARAVEL-RUST.md) · [wayfinder](../wayfinders/laravel-rust.md) · [modules](../../modules/laravel-rust/README.md)) replace Laravel PHP for the backend/API layer (including `/api/v1` parity) while directly reusing this project's Inertia 3 React and Vue frontend modules.

## Module indexes

- [Core domain modules](core/README.md) — 108 specification documents
- [API modules](api/README.md) — 108 specification documents
- [Feature specifications](features/README.md) — 108 specification documents
- [Filament modules](filament/README.md) — 108 specification documents
- [Livewire modules](livewire/README.md) — 108 specification documents
- [React modules](react/README.md) — 108 specification documents
- [Vue modules](vue/README.md) — 108 specification documents
- [Nuxt modules](nuxt/README.md) — 108 specification documents
- [Flutter modules](flutter/README.md) — 108 specification documents
- [React Native modules](react-native/README.md) — 108 specification documents

## Source and additional presentation options

- [Observed source modules](SOURCE-MODULES.md) — exact manifest identities and commit-pinned source links.
- [Next.js module plan](nextjs/README.md) — API-consuming React adapters and shared component boundaries.

- [Application capability map](SOURCE-APPLICATION.md) — implementations outside `modules/`, current API entry points, checkout, permissions, and extraction guidance.

- [Design-to-source reconciliation](SOURCE-MAPPING.md) — exact package identities, retained aliases, unmatched observed modules, and source implementation references.

- [Project clone development guide](DEVELOPMENT.md) — requirements, actual scripts, setup, module selection, verification and updates.

## Catering across every delivery layer

See the [Catering delivery map](CATERING.md), including core, API, web, mobile and desktop plans. Dedicated [Dart mobile](dart-mobile/README.md) and [Dart desktop](dart-desktop/README.md) indexes cover the separate hosts.
