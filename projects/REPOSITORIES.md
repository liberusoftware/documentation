# Project repositories by presentation

Choose the product and the delivery boundary separately. Each product has a Laravel API backend repository and separate repositories for its selected presentations. New shells derive from the matching Boilerplate foundation; the existing Filament applications retain their source and module composition. The new skeletons provide application structure and build configuration, not feature parity or completed product/API integrations.

| Presentation | Boilerplate | Application boundary |
| --- | --- | --- |
| Laravel · API | [Backend foundation](https://github.com/liberusoftware/project-boilerplate-laravel-api) | Shared product HTTP backend for independently deployed web, mobile and desktop clients; see [laravel-api wayfinder](wayfinders/laravel-api.md) |
| Laravel · Filament | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-filament) | PHP/Composer Laravel host with Filament panels |
| Laravel · Inertia · Vue | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-vue) | Laravel routes and sessions with Vue pages over the Inertia protocol |
| Laravel · Inertia · React | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-react) | Laravel routes and sessions with React pages over the Inertia protocol |
| Laravel · Rust | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-rust) | Full-stack Rust (Axum/Tokio/SQLx) host reusing Liberu's Inertia 3 React/Vue frontend and optional `/api/v1` parity |
| Laravel · Go | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-go) | Full-stack Go (`net/http`/Chi/pgx) host reusing Liberu's Inertia 3 React/Vue frontend and optional `/api/v1` parity |
| Nuxt · Vue | [Start here](https://github.com/liberusoftware/project-boilerplate-nuxt-vue) | Independent Vue application with Nuxt server rendering and reviewed API integration |
| Next.js · React | [Start here](https://github.com/liberusoftware/project-boilerplate-next-react) | Independent React application with explicit Next.js server/client boundaries |
| React Native · Expo | [Start here](https://github.com/liberusoftware/project-boilerplate-mobile-react) | Native iOS/Android application using React Native and Expo |
| Flutter · Mobile | [Start here](https://github.com/liberusoftware/project-boilerplate-mobile-flutter) | Flutter iOS/Android application using Dart and mobile widgets |
| Dart · Desktop | [Start here](https://github.com/liberusoftware/project-boilerplate-dart-desktop) | Dedicated Dart desktop application with a Flutter host for Linux, macOS and Windows |
| Dart · Mobile | [Start here](https://github.com/liberusoftware/project-boilerplate-dart-mobile) | Separate Dart mobile application with a Flutter host for iOS and Android |

## Laravel applications

The `-laravel-api` repositories are the shared backend for Next.js, Nuxt, Flutter, React Native and Dart clients; see [backend ownership and client integration](../guides/LARAVEL-API-BACKENDS.md) and [laravel-api wayfinder](wayfinders/laravel-api.md). The `-laravel-rust` and `-laravel-go` repositories are self-contained full-stack Rust and Go hosts that reuse Liberu's Inertia 3 React/Vue frontend specifications; see [LARAVEL-RUST.md](../standards/LARAVEL-RUST.md) and [LARAVEL-GO.md](../standards/LARAVEL-GO.md). Links identify the canonical repository names; provisioning status is tracked in [IMPLEMENTATION-ISSUES.md](IMPLEMENTATION-ISSUES.md).

| Project | Laravel · API backend | Laravel · Filament | Laravel · Inertia · Vue | Laravel · Inertia · React | Laravel · Rust | Laravel · Go |
| --- | --- | --- | --- | --- | --- | --- |
| Boilerplate | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-api) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-filament) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-rust) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-go) |
| Accounting ERP | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-api) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-filament) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-rust) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-go) |
| Automation | [Repository](https://github.com/liberusoftware/project-automation-laravel-api) | [Repository](https://github.com/liberusoftware/project-automation-laravel-filament) | [Repository](https://github.com/liberusoftware/project-automation-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-automation-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-automation-laravel-rust) | [Repository](https://github.com/liberusoftware/project-automation-laravel-go) |
| Billing | [Repository](https://github.com/liberusoftware/project-billing-laravel-api) | [Repository](https://github.com/liberusoftware/project-billing-laravel-filament) | [Repository](https://github.com/liberusoftware/project-billing-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-billing-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-billing-laravel-rust) | [Repository](https://github.com/liberusoftware/project-billing-laravel-go) |
| Browser Game | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-api) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-filament) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-rust) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-go) |
| CMS | [Repository](https://github.com/liberusoftware/project-cms-laravel-api) | [Repository](https://github.com/liberusoftware/project-cms-laravel-filament) | [Repository](https://github.com/liberusoftware/project-cms-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-cms-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-cms-laravel-rust) | [Repository](https://github.com/liberusoftware/project-cms-laravel-go) |
| Control Panel | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-api) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-filament) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-rust) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-go) |
| CRM | [Repository](https://github.com/liberusoftware/project-crm-laravel-api) | [Repository](https://github.com/liberusoftware/project-crm-laravel-filament) | [Repository](https://github.com/liberusoftware/project-crm-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-crm-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-crm-laravel-rust) | [Repository](https://github.com/liberusoftware/project-crm-laravel-go) |
| Ecommerce | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-api) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-filament) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-rust) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-go) |
| Enterprise SAP | [Repository](https://github.com/liberusoftware/project-enterprise-sap-laravel-api) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-laravel-filament) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-laravel-rust) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-laravel-go) |
| Genealogy | [Repository](https://github.com/liberusoftware/project-genealogy-laravel-api) | [Repository](https://github.com/liberusoftware/project-genealogy-laravel-filament) | [Repository](https://github.com/liberusoftware/project-genealogy-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-genealogy-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-genealogy-laravel-rust) | [Repository](https://github.com/liberusoftware/project-genealogy-laravel-go) |
| Liberu Platform | [Repository](https://github.com/liberusoftware/project-liberu-official-laravel-api) | [Repository](https://github.com/liberusoftware/project-liberu-official-laravel-filament) | [Repository](https://github.com/liberusoftware/project-liberu-official-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-liberu-official-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-liberu-official-laravel-rust) | [Repository](https://github.com/liberusoftware/project-liberu-official-laravel-go) |
| Maintenance | [Repository](https://github.com/liberusoftware/project-maintenance-laravel-api) | [Repository](https://github.com/liberusoftware/project-maintenance-laravel-filament) | [Repository](https://github.com/liberusoftware/project-maintenance-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-maintenance-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-maintenance-laravel-rust) | [Repository](https://github.com/liberusoftware/project-maintenance-laravel-go) |
| Music DAW | [Repository](https://github.com/liberusoftware/project-music-daw-laravel-api) | [Repository](https://github.com/liberusoftware/project-music-daw-laravel-filament) | [Repository](https://github.com/liberusoftware/project-music-daw-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-music-daw-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-music-daw-laravel-rust) | [Repository](https://github.com/liberusoftware/project-music-daw-laravel-go) |
| Real Estate | [Repository](https://github.com/liberusoftware/project-real-estate-laravel-api) | [Repository](https://github.com/liberusoftware/project-real-estate-laravel-filament) | [Repository](https://github.com/liberusoftware/project-real-estate-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-real-estate-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-real-estate-laravel-rust) | [Repository](https://github.com/liberusoftware/project-real-estate-laravel-go) |
| Social Network | [Repository](https://github.com/liberusoftware/project-social-network-laravel-api) | [Repository](https://github.com/liberusoftware/project-social-network-laravel-filament) | [Repository](https://github.com/liberusoftware/project-social-network-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-social-network-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-social-network-laravel-rust) | [Repository](https://github.com/liberusoftware/project-social-network-laravel-go) |

## Independent web applications

| Project | Nuxt · Vue | Next.js · React |
| --- | --- | --- |
| Boilerplate | [Repository](https://github.com/liberusoftware/project-boilerplate-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-boilerplate-next-react) |
| Accounting ERP | [Repository](https://github.com/liberusoftware/project-accounting-erp-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-accounting-erp-next-react) |
| Automation | [Repository](https://github.com/liberusoftware/project-automation-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-automation-next-react) |
| Billing | [Repository](https://github.com/liberusoftware/project-billing-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-billing-next-react) |
| Browser Game | [Repository](https://github.com/liberusoftware/project-browser-game-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-browser-game-next-react) |
| CMS | [Repository](https://github.com/liberusoftware/project-cms-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-cms-next-react) |
| Control Panel | [Repository](https://github.com/liberusoftware/project-control-panel-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-control-panel-next-react) |
| CRM | [Repository](https://github.com/liberusoftware/project-crm-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-crm-next-react) |
| Ecommerce | [Repository](https://github.com/liberusoftware/project-ecommerce-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-ecommerce-next-react) |
| Enterprise SAP | [Repository](https://github.com/liberusoftware/project-enterprise-sap-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-next-react) |
| Genealogy | [Repository](https://github.com/liberusoftware/project-genealogy-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-genealogy-next-react) |
| Liberu Platform | [Repository](https://github.com/liberusoftware/project-liberu-official-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-liberu-official-next-react) |
| Maintenance | [Repository](https://github.com/liberusoftware/project-maintenance-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-maintenance-next-react) |
| Music DAW | [Repository](https://github.com/liberusoftware/project-music-daw-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-music-daw-next-react) |
| Real Estate | [Repository](https://github.com/liberusoftware/project-real-estate-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-real-estate-next-react) |
| Social Network | [Repository](https://github.com/liberusoftware/project-social-network-nuxt-vue) | [Repository](https://github.com/liberusoftware/project-social-network-next-react) |

## Mobile and desktop applications

| Project | React Native · Expo | Flutter · Mobile | Dart · Mobile | Dart · Desktop |
| --- | --- | --- | --- | --- |
| Boilerplate | [Repository](https://github.com/liberusoftware/project-boilerplate-mobile-react) | [Repository](https://github.com/liberusoftware/project-boilerplate-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-boilerplate-dart-mobile) | [Repository](https://github.com/liberusoftware/project-boilerplate-dart-desktop) |
| Accounting ERP | [Repository](https://github.com/liberusoftware/project-accounting-erp-mobile-react) | [Repository](https://github.com/liberusoftware/project-accounting-erp-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-accounting-erp-dart-mobile) | [Repository](https://github.com/liberusoftware/project-accounting-erp-dart-desktop) |
| Automation | [Repository](https://github.com/liberusoftware/project-automation-mobile-react) | [Repository](https://github.com/liberusoftware/project-automation-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-automation-dart-mobile) | [Repository](https://github.com/liberusoftware/project-automation-dart-desktop) |
| Billing | [Repository](https://github.com/liberusoftware/project-billing-mobile-react) | [Repository](https://github.com/liberusoftware/project-billing-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-billing-dart-mobile) | [Repository](https://github.com/liberusoftware/project-billing-dart-desktop) |
| Browser Game | [Repository](https://github.com/liberusoftware/project-browser-game-mobile-react) | [Repository](https://github.com/liberusoftware/project-browser-game-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-browser-game-dart-mobile) | [Repository](https://github.com/liberusoftware/project-browser-game-dart-desktop) |
| CMS | [Repository](https://github.com/liberusoftware/project-cms-mobile-react) | [Repository](https://github.com/liberusoftware/project-cms-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-cms-dart-mobile) | [Repository](https://github.com/liberusoftware/project-cms-dart-desktop) |
| Control Panel | [Repository](https://github.com/liberusoftware/project-control-panel-mobile-react) | [Repository](https://github.com/liberusoftware/project-control-panel-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-control-panel-dart-mobile) | [Repository](https://github.com/liberusoftware/project-control-panel-dart-desktop) |
| CRM | [Repository](https://github.com/liberusoftware/project-crm-mobile-react) | [Repository](https://github.com/liberusoftware/project-crm-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-crm-dart-mobile) | [Repository](https://github.com/liberusoftware/project-crm-dart-desktop) |
| Ecommerce | [Repository](https://github.com/liberusoftware/project-ecommerce-mobile-react) | [Repository](https://github.com/liberusoftware/project-ecommerce-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-ecommerce-dart-mobile) | [Repository](https://github.com/liberusoftware/project-ecommerce-dart-desktop) |
| Enterprise SAP | [Repository](https://github.com/liberusoftware/project-enterprise-sap-mobile-react) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-dart-mobile) | [Repository](https://github.com/liberusoftware/project-enterprise-sap-dart-desktop) |
| Genealogy | [Repository](https://github.com/liberusoftware/project-genealogy-mobile-react) | [Repository](https://github.com/liberusoftware/project-genealogy-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-genealogy-dart-mobile) | [Repository](https://github.com/liberusoftware/project-genealogy-dart-desktop) |
| Liberu Platform | [Repository](https://github.com/liberusoftware/project-liberu-official-mobile-react) | [Repository](https://github.com/liberusoftware/project-liberu-official-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-liberu-official-dart-mobile) | [Repository](https://github.com/liberusoftware/project-liberu-official-dart-desktop) |
| Maintenance | [Repository](https://github.com/liberusoftware/project-maintenance-mobile-react) | [Repository](https://github.com/liberusoftware/project-maintenance-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-maintenance-dart-mobile) | [Repository](https://github.com/liberusoftware/project-maintenance-dart-desktop) |
| Music DAW | [Repository](https://github.com/liberusoftware/project-music-daw-mobile-react) | [Repository](https://github.com/liberusoftware/project-music-daw-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-music-daw-dart-mobile) | [Repository](https://github.com/liberusoftware/project-music-daw-dart-desktop) |
| Real Estate | [Repository](https://github.com/liberusoftware/project-real-estate-mobile-react) | [Repository](https://github.com/liberusoftware/project-real-estate-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-real-estate-dart-mobile) | [Repository](https://github.com/liberusoftware/project-real-estate-dart-desktop) |
| Social Network | [Repository](https://github.com/liberusoftware/project-social-network-mobile-react) | [Repository](https://github.com/liberusoftware/project-social-network-mobile-flutter) | [Repository](https://github.com/liberusoftware/project-social-network-dart-mobile) | [Repository](https://github.com/liberusoftware/project-social-network-dart-desktop) |

## Initialize a new application

Use the layer's Boilerplate repository as the GitHub template. Replace the owner/project values and use a repository name appropriate to the intended product:

```bash
gh repo create YOUR-OWNER/YOUR-PROJECT --template liberusoftware/project-boilerplate-next-react --private --clone
cd YOUR-PROJECT
```

For another presentation, select the corresponding Boilerplate slug from the table. Cloning a named product skeleton is appropriate when you want that product's documentation and composition entry points. Follow its README, `AGENTS.md`, declared toolchain and committed locks. The user-facing name, application/bundle IDs and environment configuration must be set for the deployment; a GitHub rename does not change package or store identities.

| Surface | Initialize and check |
| --- | --- |
| Laravel + Inertia | Copy `.env.example`; `composer install`; `npm ci`; generate a new local application key; configure a new local database; `php artisan migrate`; `php artisan test`; `npm run typecheck`; `npm run build` |
| Laravel Rust (Full-Stack + Inertia) | Copy `.env.example`; configure `DATABASE_URL` and session/encryption keys; `cargo run -- migrate`; `cargo test --workspace`; `npm ci`; `npm run typecheck`; `npm run build` |
| Laravel Go (Full-Stack + Inertia) | Copy `.env.example`; configure `DATABASE_URL` and session/encryption keys; `go run ./cmd/app migrate`; `go test -race ./...`; `npm ci`; `npm run typecheck`; `npm run build` |
| Existing Laravel + Filament | Follow the preserved application README and actual Composer/npm scripts; select compatible core and Filament modules through documented lifecycle hooks |
| Next.js | Copy `.env.example` to `.env.local`; `npm ci`; `npm run lint`; `npm run typecheck`; `npm run build`; `npm run dev` |
| Nuxt | Copy `.env.example` to `.env`; `npm ci`; `npm run typecheck`; `npm run build`; `npm run dev` |
| React Native + Expo | `npm ci`; `npm run lint`; `npm run typecheck`; `npm run export`; `npm start`; configure native IDs and use a reviewed development/release build for real devices |
| Flutter / Dart mobile | Use `.flutter-version`; `flutter pub get`; `flutter analyze`; `flutter test`; `flutter run -d <device-id>` |
| Dart desktop | Use `.flutter-version`; install native tools for the target OS; `flutter pub get`; `flutter analyze`; `flutter test`; `flutter run -d linux`, `macos` or `windows` |

Generate keys only for a new local application. Never replace a production application key as part of setup. Inertia shares Laravel routes/session middleware; independent web and device clients use reviewed APIs. Keep tenant authorization and domain transitions authoritative in Laravel. The Dart desktop/mobile repositories use Flutter native hosts and remain independent applications with separate platform configuration.

For complete layer instructions, use the [presentation runbooks](../guides/presentation/README.md), including [Dart desktop/mobile](../guides/presentation/DART.md). Independent modules retain Composer, npm or pub manifests appropriate to their runtime. A repository is not a registry publication, and a declared framework peer is not proof of implemented behavior.

## Reusable module foundations

Application templates use `project-`; independent reusable modules use `module-`. Start capability packages from the matching module foundation and preserve their independent Composer, npm or pub metadata. These templates expose extension points; they do not implement product workflows.

| Presentation | Module foundation | Package tool |
| --- | --- | --- |
| Laravel · Filament | [module-boilerplate-filament](https://github.com/liberusoftware/module-boilerplate-filament) | Composer |
| Laravel · Inertia · Vue | [module-boilerplate-vue-inertia](https://github.com/liberusoftware/module-boilerplate-vue-inertia) | npm |
| Laravel · Inertia · React | [module-boilerplate-react-inertia](https://github.com/liberusoftware/module-boilerplate-react-inertia) | npm |
| Laravel · Rust | [module-boilerplate-laravel-rust](https://github.com/liberusoftware/module-boilerplate-laravel-rust) | Cargo (reuses Inertia npm UI) |
| Laravel · Go | [module-boilerplate-laravel-go](https://github.com/liberusoftware/module-boilerplate-laravel-go) | Go modules (reuses Inertia npm UI) |
| Nuxt · Vue | [module-boilerplate-nuxt](https://github.com/liberusoftware/module-boilerplate-nuxt) | npm |
| Next.js · React | [module-boilerplate-nextjs](https://github.com/liberusoftware/module-boilerplate-nextjs) | npm |
| React Native · Expo | [module-boilerplate-react-native](https://github.com/liberusoftware/module-boilerplate-react-native) | npm |
| Flutter · Mobile | [module-boilerplate-flutter](https://github.com/liberusoftware/module-boilerplate-flutter) | Dart/pub |
| Dart · Desktop | [module-boilerplate-dart-desktop](https://github.com/liberusoftware/module-boilerplate-dart-desktop) | Dart/pub |
| Dart · Mobile | [module-boilerplate-dart-mobile](https://github.com/liberusoftware/module-boilerplate-dart-mobile) | Dart/pub |

## Implementation wayfinders

Use the [wayfinder guide](IMPLEMENTATION-WAYFINDERS.md), [technology specifications](wayfinders/README.md) and [issue matrix](IMPLEMENTATION-ISSUES.md) to locate the implementation backlog for each non-Filament technology host. Existing Filament implementation issues are preserved.
