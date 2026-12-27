# Liberu Music Label — Technology Implementation Specifications

All 12 Liberu delivery stacks are supported with identical domain invariants and API parity:
- **Laravel 13 + Filament 5 + Livewire 4** (`project-music-label-laravel-php-filament`) — Primary label operations, catalog, rights, DDEX, and royalty admin host.
- **Laravel 13 API** (`project-music-label-laravel-api`) — Shared OpenAPI 3.1 backend for independent web/mobile/desktop clients.
- **Laravel Inertia 3 React / Vue** (`project-music-label-laravel-inertia-react`, `project-music-label-laravel-inertia-vue`) — Full-stack Inertia web workspaces.
- **Laravel Rust & Laravel Go** (`project-music-label-laravel-rust`, `project-music-label-laravel-go`) — Compiled full-stack hosts with Filament + Inertia 3 React reuse.
- **Next.js & Nuxt 4** (`project-music-label-next-react`, `project-music-label-nuxt-vue`) — Independent D2C storefronts, EPKs, and artist portals.
- **React Native Expo, Flutter, Dart Mobile, Dart Desktop** (`project-music-label-mobile-react`, `project-music-label-mobile-flutter`, `project-music-label-dart-mobile`, `project-music-label-dart-desktop`) — Artist/A&R mobile apps and Dart desktop DDEX/catalog workstation.
