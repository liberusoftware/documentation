# Liberu Banking — Technology Implementation Specifications

All 12 Liberu delivery stacks are supported across **desktop, web, and mobile** with identical domain invariants and API parity:
- **Web — Laravel 13 + Filament 5 + Livewire 4** (`project-banking-laravel-php-filament`) — Primary banking operations, KYC/AML review, treasury, and admin host.
- **Shared API — Laravel 13 API** (`project-banking-laravel-api`) — Shared OpenAPI 3.1 backend for independent web, mobile, and desktop clients.
- **Web — Laravel Inertia 3 React / Vue** (`project-banking-laravel-inertia-react`, `project-banking-laravel-inertia-vue`) — Full-stack Inertia web banking & business workspaces.
- **Web — Laravel Rust & Laravel Go** (`project-banking-laravel-rust`, `project-banking-laravel-go`) — Compiled full-stack hosts with Filament + Inertia 3 React reuse.
- **Web — Next.js & Nuxt 4** (`project-banking-next-react`, `project-banking-nuxt-vue`) — Independent SSR/SPA personal & business web banking portals.
- **Mobile — React Native Expo, Flutter, Dart Mobile** (`project-banking-mobile-react`, `project-banking-mobile-flutter`, `project-banking-dart-mobile`) — iOS/Android mobile banking apps with biometric step-up auth, card controls, FX, crypto & shares.
- **Desktop — Dart Desktop** (`project-banking-dart-desktop`) — Cross-platform Linux/macOS/Windows desktop banking, treasury & multi-pane FX/crypto/shares workstation.
