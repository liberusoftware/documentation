# Liberu Music

**API backend:** [`project-music-daw-laravel-api`](https://github.com/liberusoftware/project-music-daw-laravel-api) is being introduced as this product’s shared Laravel backend for Next.js, Nuxt, Flutter, React Native and Dart mobile/desktop clients. See [backend ownership and integration](../../guides/LARAVEL-API-BACKENDS.md).

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

Start with the [product scope](MUSIC.md), [independent module technical specifications](MODULE-SPECIFICATIONS.md), [runtime architecture](ARCHITECTURE.md), [presentation and mobile support](PRESENTATION.md), [foundation adoption](FOUNDATION.md) and [delivery plan](DEVELOPMENT.md).

## Module plans

- [Domain specifications: 22 module plans](features/README.md)
- [Core: 22 module plans](core/README.md)
- [API: 22 module plans](api/README.md)
- [Filament: 22 module plans](filament/README.md)
- [Livewire: 22 module plans](livewire/README.md)
- [React + Inertia: 22 module plans](react/README.md)
- [Vue + Inertia: 22 module plans](vue/README.md)
- [Nuxt: 22 module plans](nuxt/README.md)
- [Next.js: 22 module plans](nextjs/README.md)
- [React Native + Expo: 22 module plans](react-native/README.md)
- [Flutter: 22 module plans](flutter/README.md)

- [Design-to-source reconciliation](SOURCE-MAPPING.md) — exact package identities, retained aliases, unmatched observed modules, and source implementation references.

**Go & Rust full-stack backends:** `project-music-daw-laravel-go` ([Laravel Go standard](../../standards/LARAVEL-GO.md) · [wayfinder](../wayfinders/laravel-go.md) · [modules](../../modules/laravel-go/README.md)) and `project-music-daw-laravel-rust` ([Laravel Rust standard](../../standards/LARAVEL-RUST.md) · [wayfinder](../wayfinders/laravel-rust.md) · [modules](../../modules/laravel-rust/README.md)) replace Laravel PHP for the backend/API layer (including `/api/v1` parity) while directly reusing this project's Inertia 3 React and Vue frontend modules.
