# CRM — Developer Documentation

**API backend:** [`project-crm-laravel-api`](https://github.com/liberusoftware/project-crm-laravel-api) is being introduced as this product’s shared Laravel backend for Next.js, Nuxt, Flutter, React Native and Dart mobile/desktop clients. See [backend ownership and integration](../../guides/LARAVEL-API-BACKENDS.md).

**Scope:** CRM modules

**Go & Rust full-stack backends:** `project-crm-laravel-go` ([Laravel Go standard](../../standards/LARAVEL-GO.md) · [wayfinder](../wayfinders/laravel-go.md) · [modules](../../modules/laravel-go/README.md)) and `project-crm-laravel-rust` ([Laravel Rust standard](../../standards/LARAVEL-RUST.md) · [wayfinder](../wayfinders/laravel-rust.md) · [modules](../../modules/laravel-rust/README.md)) replace Laravel PHP for the backend/API layer (including `/api/v1` parity) while directly reusing this project's Inertia 3 React and Vue frontend modules.

## Module indexes

- [Core domain modules](core/README.md) — 218 specification documents
- [API modules](api/README.md) — 218 specification documents
- [Feature specifications](features/README.md) — 218 specification documents
- [Filament modules](filament/README.md) — 218 specification documents
- [Livewire modules](livewire/README.md) — 218 specification documents
- [React modules](react/README.md) — 218 specification documents
- [Vue modules](vue/README.md) — 218 specification documents
- [Nuxt modules](nuxt/README.md) — 218 specification documents
- [Flutter modules](flutter/README.md) — 218 specification documents
- [React Native modules](react-native/README.md) — 218 specification documents

## Source and additional presentation options

- [Observed source modules](SOURCE-MODULES.md) — exact manifest identities and commit-pinned source links.
- [Next.js module plan](nextjs/README.md) — API-consuming React adapters and shared component boundaries.

- [Design-to-source reconciliation](SOURCE-MAPPING.md) — exact package identities, retained aliases, unmatched observed modules, and source implementation references.

- [Project clone development guide](DEVELOPMENT.md) — requirements, actual scripts, setup, module selection, verification and updates.

- [Sales-pipeline walkthrough](guides/SALES-PIPELINES.md) — source-backed user flow, API operations, UI behavior and integration gaps.
