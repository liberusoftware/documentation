# Project repositories by presentation

Choose the product and delivery boundary separately. Each product has a Laravel API backend and separate repositories for selected presentations. New shells derive from the matching Boilerplate foundation; existing Filament applications retain their source and module composition. Skeletons provide application structure and build configuration, not feature parity or completed integrations.

| Presentation | Boilerplate | Application boundary |
| --- | --- | --- |
| Laravel · API | [Backend foundation](https://github.com/liberusoftware/project-boilerplate-laravel-api) | Shared product HTTP backend for independently deployed clients |
| Laravel · Filament | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-filament) | PHP/Composer Laravel host with Filament panels |
| Laravel · Inertia · Vue | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-vue) | Laravel routes/sessions with Vue pages over Inertia |
| Laravel · Inertia · React | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-react) | Laravel routes/sessions with React pages over Inertia |
| Laravel · Rust | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-rust) | Full-stack Rust (Axum/Tokio/SQLx), Inertia 3 React/Vue reuse and optional API parity |
| Laravel · Go | [Start here](https://github.com/liberusoftware/project-boilerplate-laravel-go) | Full-stack Go (net/http/Chi/pgx), Inertia 3 React/Vue reuse and optional API parity |
| Nuxt · Vue | [Start here](https://github.com/liberusoftware/project-boilerplate-nuxt-vue) | Independent Vue SSR application |
| Next.js · React | [Start here](https://github.com/liberusoftware/project-boilerplate-next-react) | Independent React application |
| React Native · Expo | [Start here](https://github.com/liberusoftware/project-boilerplate-mobile-react) | Native iOS/Android application |
| Flutter · Mobile | [Start here](https://github.com/liberusoftware/project-boilerplate-mobile-flutter) | Flutter iOS/Android application |
| Dart · Desktop | [Start here](https://github.com/liberusoftware/project-boilerplate-dart-desktop) | Desktop application for Linux, macOS and Windows |
| Dart · Mobile | [Start here](https://github.com/liberusoftware/project-boilerplate-dart-mobile) | Separate Dart mobile application for iOS and Android |

## Laravel applications

Laravel API repositories are shared backends for independent clients. Laravel Rust and Go repositories are self-contained full-stack hosts that reuse Liberu Inertia frontend specifications. See [backend ownership](../guides/LARAVEL-API-BACKENDS.md), [Rust standard](../standards/LARAVEL-RUST.md) and [Go standard](../standards/LARAVEL-GO.md).

| Project | API backend | Filament | Inertia Vue | Inertia React | Rust | Go |
| --- | --- | --- | --- | --- | --- | --- |
| Boilerplate | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-api) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-filament) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-rust) | [Repository](https://github.com/liberusoftware/project-boilerplate-laravel-go) |
| Accounting ERP | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-api) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-filament) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-rust) | [Repository](https://github.com/liberusoftware/project-accounting-erp-laravel-go) |
| Automation | [Repository](https://github.com/liberusoftware/project-automation-laravel-api) | [Repository](https://github.com/liberusoftware/project-automation-laravel-filament) | [Repository](https://github.com/liberusoftware/project-automation-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-automation-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-automation-laravel-rust) | [Repository](https://github.com/liberusoftware/project-automation-laravel-go) |
| Banking | [Repository](https://github.com/liberusoftware/project-banking-laravel-api) | [Repository](https://github.com/liberusoftware/project-banking-laravel-php-filament) | [Repository](https://github.com/liberusoftware/project-banking-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-banking-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-banking-laravel-rust) | [Repository](https://github.com/liberusoftware/project-banking-laravel-go) |
| Billing | [Repository](https://github.com/liberusoftware/project-billing-laravel-api) | [Repository](https://github.com/liberusoftware/project-billing-laravel-filament) | [Repository](https://github.com/liberusoftware/project-billing-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-billing-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-billing-laravel-rust) | [Repository](https://github.com/liberusoftware/project-billing-laravel-go) |
| Browser Game | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-api) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-filament) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-rust) | [Repository](https://github.com/liberusoftware/project-browser-game-laravel-go) |
| CMS | [Repository](https://github.com/liberusoftware/project-cms-laravel-api) | [Repository](https://github.com/liberusoftware/project-cms-laravel-filament) | [Repository](https://github.com/liberusoftware/project-cms-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-cms-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-cms-laravel-rust) | [Repository](https://github.com/liberusoftware/project-cms-laravel-go) |
| Control Panel | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-api) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-filament) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-rust) | [Repository](https://github.com/liberusoftware/project-control-panel-laravel-go) |
| CRM | [Repository](https://github.com/liberusoftware/project-crm-laravel-api) | [Repository](https://github.com/liberusoftware/project-crm-laravel-filament) | [Repository](https://github.com/liberusoftware/project-crm-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-crm-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-crm-laravel-rust) | [Repository](https://github.com/liberusoftware/project-crm-laravel-go) |
| Ecommerce | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-api) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-filament) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-rust) | [Repository](https://github.com/liberusoftware/project-ecommerce-laravel-go) |
| Healthcare | [Repository](https://github.com/liberusoftware/project-healthcare-laravel-api) | [Repository](https://github.com/liberusoftware/project-healthcare-laravel-php-filament) | [Repository](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-healthcare-laravel-rust) | [Repository](https://github.com/liberusoftware/project-healthcare-laravel-go) |
| Music Label | [Repository](https://github.com/liberusoftware/project-music-label-laravel-api) | [Repository](https://github.com/liberusoftware/project-music-label-laravel-php-filament) | [Repository](https://github.com/liberusoftware/project-music-label-laravel-inertia-vue) | [Repository](https://github.com/liberusoftware/project-music-label-laravel-inertia-react) | [Repository](https://github.com/liberusoftware/project-music-label-laravel-rust) | [Repository](https://github.com/liberusoftware/project-music-label-laravel-go) |

## Liberu Health — provisioned application hosts

The product scope and stack specifications are in [projects/healthcare](healthcare/README.md).

| Stack | Repository |
| --- | --- |
| Laravel Filament / Livewire | [project-healthcare-laravel-php-filament](https://github.com/liberusoftware/project-healthcare-laravel-php-filament) |
| Laravel API | [project-healthcare-laravel-api](https://github.com/liberusoftware/project-healthcare-laravel-api) |
| Laravel Inertia React | [project-healthcare-laravel-inertia-react](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react) |
| Laravel Inertia Vue | [project-healthcare-laravel-inertia-vue](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue) |
| Laravel Rust | [project-healthcare-laravel-rust](https://github.com/liberusoftware/project-healthcare-laravel-rust) |
| Laravel Go | [project-healthcare-laravel-go](https://github.com/liberusoftware/project-healthcare-laravel-go) |
| Next.js React | [project-healthcare-next-react](https://github.com/liberusoftware/project-healthcare-next-react) |
| Nuxt Vue | [project-healthcare-nuxt-vue](https://github.com/liberusoftware/project-healthcare-nuxt-vue) |
| React Native Expo | [project-healthcare-mobile-react](https://github.com/liberusoftware/project-healthcare-mobile-react) |
| Flutter mobile | [project-healthcare-mobile-flutter](https://github.com/liberusoftware/project-healthcare-mobile-flutter) |
| Dart mobile | [project-healthcare-dart-mobile](https://github.com/liberusoftware/project-healthcare-dart-mobile) |
| Dart desktop | [project-healthcare-dart-desktop](https://github.com/liberusoftware/project-healthcare-dart-desktop) |

Independent domain modules and framework-specific module adapters are intentionally out of scope for this provisioning phase.
