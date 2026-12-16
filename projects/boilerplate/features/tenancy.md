# Boilerplate: Tenancy

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#tenancy). Extracted package reference: [`liberusoftware/tenancy`](../../../modules/source/liberusoftware--tenancy.md) (outside the earlier pinned repository snapshot; confirm manifest before adopting). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Canonical independent module specification

**Domain module:** `module-tenancy` (`liberusoftware/tenancy`)  
**Application:** Boilerplate  
**Capability group:** Tenancy  
**Source scope:** [BOILERPLATE.md](../BOILERPLATE.md)  
**Core technical spec:** [core/tenancy.md](../core/tenancy.md)  
**Architecture:** [MODULES.md](../../../architecture/MODULES.md) · [TESTING.md](../../../standards/TESTING.md) · [API.md](../../../architecture/API.md)

## 1. Purpose

Shared Filament and Jetstream team tenancy with scoped runtime context, Eloquent isolation, queue context propagation, and Spatie permission team synchronization.

## 2. Scope and capabilities

- **Package identity:** `liberusoftware/tenancy` (v`1.2.3`).
- **Namespace:** `Liberu\Foundation\Tenancy\`.
- **Dependencies:** `illuminate/support, illuminate/database, filament/filament, laravel/jetstream, spatie/laravel-permission`.
- **Declared features:** Team context, Tenant model scopes, Request context, Permission team switching

## 3. Security, privacy, and operations

- Enforce strict fail-closed `teams.id` isolation across Eloquent queries, HTTP requests, Spatie Permission team context, caches, files, and queued jobs per [TENANCY.md](../../../architecture/TENANCY.md).
- Always reset request and queue-worker tenant context in `terminate()` / `finally` blocks to prevent cross-tenant leakage on long-lived workers.
- Conceal cross-tenant resource existence (`404`) where enumeration is sensitive and audit privileged cross-team service access.

## 4. Verification strategy

- Unit and feature tests verify allowed, denied, invalid, timeout/error, and tenant-isolation paths.
- Target 100% line coverage across `src/` with no `Legacy` namespaces or duplicated host code.

<!-- feature-technology-matrix:start -->
## Cross-technology implementation plan and feature matrix

Every aspect of this capability is implemented once in the authoritative core domain module and exposed through optional one-to-one presentation and API adapters. Clients never duplicate business invariants or write directly to another module's persistence.

### Feature and domain aspect breakdown

| Feature / aspect | Domain aggregate & invariant focus | Application action, query & audit contract |
| --- | --- | --- |
| **Tenancy** | Enforce lifecycle state transitions, value-object invariants, and tenant/workspace ownership for `tenancy`. | Expose a typed command/query DTO, recheck policy at the application boundary, and emit post-commit domain/audit events. |

### Technology delivery matrix

| Technology layer | Specification | Host & skeleton repositories | Delivery boundary |
| --- | --- | --- | --- |
| Core domain (`PHP 8.5 / Laravel 13`) | [Core plan](../core/tenancy.md) | [Source map](../SOURCE-MAPPING.md#tenancy) | Authoritative domain model, actions, queries, policies, migrations, and events |
| HTTP API (`OpenAPI 3.1 / Sanctum`) | [API plan](../api/tenancy.md) | [`project-boilerplate-laravel-api`](https://github.com/liberusoftware/project-boilerplate-laravel-api) | Versioned `/api/v1` REST/OpenAPI contract for independent web, mobile, and desktop clients |
| Filament 5 (`Laravel Admin`) | [Filament plan](../filament/tenancy.md) | [`project-boilerplate-laravel-filament`](https://github.com/liberusoftware/project-boilerplate-laravel-filament) · `module-tenancy-filament` (`liberusoftware/tenancy-filament`) | Resources, schemas, tables, infolists, widgets, and panel actions |
| Livewire 4 (`Server UI`) | [Livewire plan](../livewire/tenancy.md) | [`project-boilerplate-laravel-filament`](https://github.com/liberusoftware/project-boilerplate-laravel-filament) | Server-driven reactive components and namespaced default Blade views |
| React 19.2 + Inertia 3 | [React Inertia plan](../react/tenancy.md) | [`project-boilerplate-laravel-inertia-react`](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-react) · `module-tenancy-react-inertia` (`@liberusoftware/module-tenancy-react-inertia`) | Laravel session/CSRF routes with typed Inertia page props and shared React primitives |
| Vue 3 + Inertia 3 | [Vue Inertia plan](../vue/tenancy.md) | [`project-boilerplate-laravel-inertia-vue`](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-vue) · `module-tenancy-vue-inertia` (`@liberusoftware/module-tenancy-vue-inertia`) | Laravel session/CSRF routes with Vue SFC pages and shared composables |
| Laravel Rust (`Full-Stack + Inertia`) | [Laravel Rust wayfinder](../../wayfinders/laravel-rust.md) · [Core](../core/tenancy.md) · [React](../react/tenancy.md) / [Vue](../vue/tenancy.md) | `project-boilerplate-laravel-rust` · `module-tenancy-laravel-rust` (`liberu-tenancy`) | Full-stack Rust (Axum/Tokio/SQLx) backend + optional `/api/v1` parity reusing Inertia 3 React/Vue UI |
| Laravel Go (`Full-Stack + Inertia`) | [Laravel Go wayfinder](../../wayfinders/laravel-go.md) · [Core](../core/tenancy.md) · [React](../react/tenancy.md) / [Vue](../vue/tenancy.md) | `project-boilerplate-laravel-go` · `module-tenancy-laravel-go` (`github.com/liberusoftware/module-tenancy-laravel-go`) | Full-stack Go (`net/http`/Chi/pgx) backend + optional `/api/v1` parity reusing Inertia 3 React/Vue UI |
| Nuxt 4 + Vue 3 | [Nuxt plan](../nuxt/tenancy.md) | [`project-boilerplate-nuxt-vue`](https://github.com/liberusoftware/project-boilerplate-nuxt-vue) · `module-tenancy-nuxt` (`@liberusoftware/module-tenancy-nuxt`) | Standalone Vue SSR client consuming `project-boilerplate-laravel-api` with isolated caches |
| Next.js + React 19.2 | [Next.js plan](../nextjs/tenancy.md) | [`project-boilerplate-next-react`](https://github.com/liberusoftware/project-boilerplate-next-react) · `module-tenancy-nextjs` (`@liberusoftware/module-tenancy-nextjs`) | App Router Server/Client components consuming `project-boilerplate-laravel-api` |
| React Native + Expo | [React Native plan](../react-native/tenancy.md) | [`project-boilerplate-mobile-react`](https://github.com/liberusoftware/project-boilerplate-mobile-react) · `module-tenancy-react-native` (`@liberusoftware/module-tenancy-react-native`) | Native iOS/Android mobile screens with SecureStore credentials and offline recovery |
| Flutter mobile | [Flutter plan](../flutter/tenancy.md) | [`project-boilerplate-mobile-flutter`](https://github.com/liberusoftware/project-boilerplate-mobile-flutter) · `module-tenancy-flutter` (`module_tenancy_flutter`) | Native iOS/Android Dart/Flutter widgets and typed repository client |
| Dart mobile & desktop | [Flutter & Dart plan](../flutter/tenancy.md) | [`project-boilerplate-dart-mobile`](https://github.com/liberusoftware/project-boilerplate-dart-mobile) · `module-tenancy-dart-mobile` (`module_tenancy_dart_mobile`)<br>[`project-boilerplate-dart-desktop`](https://github.com/liberusoftware/project-boilerplate-dart-desktop) · `module-tenancy-dart-desktop` (`module_tenancy_dart_desktop`) | Dedicated mobile (`iOS`/`Android`) and desktop (`Linux`/`macOS`/`Windows`) Flutter hosts |
<!-- feature-technology-matrix:end -->
