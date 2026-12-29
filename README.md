# Liberu documentation

This repository is the documentation hub for the Liberu ecosystem: Laravel applications, independent domain modules, APIs, presentation adapters, themes, engineering standards, deployment, and product scopes.

Choose a [project repository and presentation](projects/REPOSITORIES.md) for a ready-to-extend web, mobile or desktop structure. Follow the [implementation wayfinders](projects/IMPLEMENTATION-WAYFINDERS.md) and [technology specifications](projects/wayfinders/README.md) for capability backlogs, implementation methods and delivery evidence.

Each product is gaining a shared `-laravel-api` backend for its independent Next.js, Nuxt, Flutter, React Native and Dart clients. Read the [backend/client guide](guides/LARAVEL-API-BACKENDS.md) for ownership, contracts and deployment boundaries.

If you are new, start with [GETTING-STARTED.md](GETTING-STARTED.md). If you already know the solution or technology you need, use the indexes below.

## Choose your path

| You want to…                                                          | Start here                                                                                                                   |
| --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Understand the whole Liberu platform                                  | [Liberu platform scope](projects/LIBERU.md) · [Technology and solution map](TECHNOLOGIES.md)                                 |
| Learn to use an application                                           | [End-user getting started](user-guides/GETTING-STARTED.md) · [Project guides](user-guides/projects/README.md)               |
| Build a new application or package                                    | [Modules](architecture/MODULES.md) · [Laravel standard](standards/LARAVEL.md) · [Coding guidelines](standards/GUIDELINES.md) |
| Find a product capability                                             | [Application scopes](#application-scopes) · [Feature indexes](features/README.md)                                            |
| Add an API or UI adapter                                              | [API index](modules/api/README.md) · [Presentation and runtime indexes](#presentation-and-full-stack-runtime-indexes) |
| Choose React, Vue, Nuxt, Livewire, Filament, React Native, or Flutter | [Technology standards](#technology-standards) · [Technology map](TECHNOLOGIES.md)                                            |
| Design or extend a theme                                              | [Theme standard](standards/THEMES.md)                                                                                        |
| Run tests, CI, or a release                                           | [Testing](standards/TESTING.md) · [CI](standards/CI.md) · [Deployment](deployment/README.md)                                 |
| Contribute or report a vulnerability                                  | [Contributing](standards/CONTRIBUTING.md) · [Security](architecture/SECURITY.md)                                             |

## Maintain and release reusable modules

Follow the [repository and local-copy guide](guides/MODULE-REPOSITORIES.md) to keep independent module repositories synchronized with application copies. Use the [publishing runbook](guides/PACKAGE-PUBLISHING.md) for Packagist registration, Composer releases, npm publication and verified consumer upgrades. The [security issue guide](guides/SECURITY-ISSUES.md) covers reporting and response; the [audit guide](guides/SECURITY-AUDITS.md) covers dependency scans, source review, evidence and release decisions.

## How the documentation fits together

Liberu separates concerns so the same domain capability can be used by multiple applications and interfaces:

```text
Application composition
        ↓
Domain module → API contract → web or mobile presentation adapter
        ↓                         ↓
Persistence, policies, events     Theme and design-system adapter
```

- **Architecture** records boundaries and decisions: [architecture/README.md](architecture/README.md), [modules](architecture/MODULES.md), [API contracts](architecture/API.md), tenancy, teams, policies, repositories, and security.
- **Standards** define implementation quality: [standards/README.md](standards/README.md), coding, PHP, Laravel, frontend frameworks, database, themes, testing, documentation, and operations.
- **Technologies** provide language references: [technologies/README.md](technologies/README.md), [JavaScript](technologies/JAVASCRIPT.md), [TypeScript](technologies/TYPESCRIPT.md), [PHP](technologies/PHP.md), and the root [technology map](TECHNOLOGIES.md).
- **Projects** define product and application scope. Feature documents are framework-neutral; API and presentation documents are optional one-to-one adapters.

## Technology standards

Use the latest stable versions supported by the ecosystem and the consuming repository’s lock file and CI matrix. The current documentation baseline is PHP 8.5, Laravel 13, Filament 5, Livewire 4, React 19.2, Inertia 3, Vue 3, Nuxt 4, Dart 3.13.7, and Node.js 22+.

| Technology                | Liberu standard                                                                     | Official documentation                                                                                              |
| ------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| PHP and PSR               | [PHP](standards/PHP.md) · [PSR](standards/PSR.md) · [Pint](standards/PINT.md)       | [PHP](https://www.php.net/docs.php) · [PHP-FIG](https://www.php-fig.org/psr/)                                       |
| Laravel                   | [Laravel](standards/LARAVEL.md)                                                     | [Laravel 13 docs](https://laravel.com/docs/13.x) · [Laravel GitHub](https://github.com/laravel/laravel)             |
| Laravel Rust              | [Laravel Rust](standards/LARAVEL-RUST.md) · [Runbook](guides/presentation/LARAVEL-RUST.md) | [Rust docs](https://doc.rust-lang.org/) · [Axum](https://docs.rs/axum/latest/axum/) · [Inertia 3](https://inertiajs.com/docs/v3) |
| Laravel Go                | [Laravel Go](standards/LARAVEL-GO.md) · [Runbook](guides/presentation/LARAVEL-GO.md) | [Go docs](https://go.dev/doc/) · [net/http](https://pkg.go.dev/net/http) · [Inertia 3](https://inertiajs.com/docs/v3) |
| API (REST / OpenAPI 3.1)  | [API standard](standards/API.md) · [API architecture](architecture/API.md)          | [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0) · [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457)            |
| Filament                  | [Filament](standards/FILAMENT.md)                                                   | [Filament 5 docs](https://filamentphp.com/docs/5.x) · [GitHub](https://github.com/filamentphp/filament)             |
| Livewire                  | [Livewire](standards/LIVEWIRE.md)                                                   | [Documentation](https://livewire.laravel.com/docs) · [GitHub](https://github.com/livewire/livewire)                 |
| React                     | [React](standards/REACT.md)                                                         | [React docs](https://react.dev/) · [GitHub](https://github.com/facebook/react)                                      |
| Inertia                   | [Inertia](standards/INERTIA.md)                                                     | [Inertia 3 docs](https://inertiajs.com/docs/v3) · [GitHub](https://github.com/inertiajs/inertia)                    |
| Vue                       | [Vue](standards/VUE.md)                                                             | [Vue docs](https://vuejs.org/) · [GitHub](https://github.com/vuejs/core)                                            |
| Nuxt                      | [Nuxt](standards/NUXT.md)                                                           | [Nuxt 4 docs](https://nuxt.com/docs/4.x) · [GitHub](https://github.com/nuxt/nuxt)                                   |
| Dart                      | [Dart](standards/DART.md) · [Dart presentation runbook](guides/presentation/DART.md) | [Dart](https://dart.dev/guides) · [Flutter desktop](https://docs.flutter.dev/platform-integration/desktop) |
| JavaScript and TypeScript | [JavaScript](technologies/JAVASCRIPT.md) · [TypeScript](technologies/TYPESCRIPT.md) | [MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript) · [TypeScript](https://www.typescriptlang.org/docs/) |

## Application scopes

Each application scope identifies its domain modules and links to the corresponding API and presentation indexes. Counts below are specification documents, including retained aliases, rather than independent packages or released features. See the complete [projects index](projects/README.md).

| Application                                                   |                                          Modules |                                         API |                                         Filament |                                         Livewire |                                         React |                                         Vue |                                         Next.js |                                         Nuxt |                                         React Native |                                         Flutter |
| ------------------------------------------------------------- | -----------------------------------------------: | ------------------------------------------: | -----------------------------------------------: | -----------------------------------------------: | --------------------------------------------: | ------------------------------------------: | ----------------------------------------------: | -------------------------------------------: | ---------------------------------------------------: | ----------------------------------------------: |
| [Boilerplate foundation](projects/boilerplate/BOILERPLATE.md) | [68](projects/boilerplate/core/README.md) ([56 features](projects/boilerplate/features/README.md)) | [68](projects/boilerplate/api/README.md) | [68](projects/boilerplate/filament/README.md) | [68](projects/boilerplate/livewire/README.md) | [68](projects/boilerplate/react/README.md) | [68](projects/boilerplate/vue/README.md) | [68](projects/boilerplate/nextjs/README.md) | [68](projects/boilerplate/nuxt/README.md) | [68](projects/boilerplate/react-native/README.md) | [68](projects/boilerplate/flutter/README.md) |
| [Accounting](projects/accounting/ACCOUNTING.md)               |    [241](projects/accounting/features/README.md) |    [241](projects/accounting/api/README.md) |    [241](projects/accounting/filament/README.md) |    [241](projects/accounting/livewire/README.md) |    [241](projects/accounting/react/README.md) |    [241](projects/accounting/vue/README.md) |    [241](projects/accounting/nextjs/README.md) |    [241](projects/accounting/nuxt/README.md) |    [241](projects/accounting/react-native/README.md) |    [241](projects/accounting/flutter/README.md) |
| [Automation](projects/automation/AUTOMATION.md)               |     [57](projects/automation/features/README.md) |     [57](projects/automation/api/README.md) |     [57](projects/automation/filament/README.md) |     [57](projects/automation/livewire/README.md) |     [57](projects/automation/react/README.md) |     [57](projects/automation/vue/README.md) |     [57](projects/automation/nextjs/README.md) |     [57](projects/automation/nuxt/README.md) |     [57](projects/automation/react-native/README.md) |     [57](projects/automation/flutter/README.md) |
| [Billing](projects/billing/BILLING.md)                        |        [82](projects/billing/features/README.md) |        [82](projects/billing/api/README.md) |        [82](projects/billing/filament/README.md) |        [82](projects/billing/livewire/README.md) |        [82](projects/billing/react/README.md) |        [82](projects/billing/vue/README.md) |        [82](projects/billing/nextjs/README.md) |        [82](projects/billing/nuxt/README.md) |        [82](projects/billing/react-native/README.md) |        [82](projects/billing/flutter/README.md) |
| [Browser Game](projects/browser-game/BROWSER-GAME.md)         |   [61](projects/browser-game/features/README.md) |   [61](projects/browser-game/api/README.md) |   [61](projects/browser-game/filament/README.md) |   [61](projects/browser-game/livewire/README.md) |   [61](projects/browser-game/react/README.md) |   [61](projects/browser-game/vue/README.md) |   [61](projects/browser-game/nextjs/README.md) |   [61](projects/browser-game/nuxt/README.md) |   [61](projects/browser-game/react-native/README.md) |   [61](projects/browser-game/flutter/README.md) |
| [CMS](projects/cms/CMS.md)                                    |            [249](projects/cms/features/README.md) |            [249](projects/cms/api/README.md) |            [249](projects/cms/filament/README.md) |            [249](projects/cms/livewire/README.md) |            [249](projects/cms/react/README.md) |            [249](projects/cms/vue/README.md) |            [249](projects/cms/nextjs/README.md) |            [249](projects/cms/nuxt/README.md) |            [249](projects/cms/react-native/README.md) |            [249](projects/cms/flutter/README.md) |
| [Control Panel](projects/control-panel/CONTROL-PANEL.md)      |  [61](projects/control-panel/features/README.md) |  [61](projects/control-panel/api/README.md) |  [61](projects/control-panel/filament/README.md) |  [61](projects/control-panel/livewire/README.md) |  [61](projects/control-panel/react/README.md) |  [61](projects/control-panel/vue/README.md) |  [61](projects/control-panel/nextjs/README.md) |  [61](projects/control-panel/nuxt/README.md) |  [61](projects/control-panel/react-native/README.md) |  [61](projects/control-panel/flutter/README.md) |
| [CRM](projects/crm/CRM.md)                                    |            [218](projects/crm/features/README.md) |            [218](projects/crm/api/README.md) |            [218](projects/crm/filament/README.md) |            [218](projects/crm/livewire/README.md) |            [218](projects/crm/react/README.md) |            [218](projects/crm/vue/README.md) |            [218](projects/crm/nextjs/README.md) |            [218](projects/crm/nuxt/README.md) |            [218](projects/crm/react-native/README.md) |            [218](projects/crm/flutter/README.md) |
| [Ecommerce](projects/ecommerce/ECOMMERCE.md)                  |     [108](projects/ecommerce/features/README.md) |     [108](projects/ecommerce/api/README.md) |     [108](projects/ecommerce/filament/README.md) |     [108](projects/ecommerce/livewire/README.md) |     [108](projects/ecommerce/react/README.md) |     [108](projects/ecommerce/vue/README.md) |     [108](projects/ecommerce/nextjs/README.md) |     [108](projects/ecommerce/nuxt/README.md) |     [108](projects/ecommerce/react-native/README.md) |     [108](projects/ecommerce/flutter/README.md) |
| [Genealogy](projects/genealogy/GENEALOGY.md)                  |      [62](projects/genealogy/features/README.md) |      [62](projects/genealogy/api/README.md) |      [62](projects/genealogy/filament/README.md) |      [62](projects/genealogy/livewire/README.md) |      [62](projects/genealogy/react/README.md) |      [62](projects/genealogy/vue/README.md) |      [62](projects/genealogy/nextjs/README.md) |      [62](projects/genealogy/nuxt/README.md) |      [62](projects/genealogy/react-native/README.md) |      [62](projects/genealogy/flutter/README.md) |
| [Liberu Platform](projects/LIBERU.md)                         |          [4](projects/liberu/features/README.md) |          [4](projects/liberu/api/README.md) |          [4](projects/liberu/filament/README.md) |          [4](projects/liberu/livewire/README.md) |          [4](projects/liberu/react/README.md) |          [4](projects/liberu/vue/README.md) |          [4](projects/liberu/nextjs/README.md) |          [4](projects/liberu/nuxt/README.md) |          [4](projects/liberu/react-native/README.md) |          [4](projects/liberu/flutter/README.md) |
| [Maintenance](projects/maintenance/MAINTENANCE.md)            |    [60](projects/maintenance/features/README.md) |    [60](projects/maintenance/api/README.md) |    [60](projects/maintenance/filament/README.md) |    [60](projects/maintenance/livewire/README.md) |    [60](projects/maintenance/react/README.md) |    [60](projects/maintenance/vue/README.md) |    [60](projects/maintenance/nextjs/README.md) |    [60](projects/maintenance/nuxt/README.md) |    [60](projects/maintenance/react-native/README.md) |    [60](projects/maintenance/flutter/README.md) |
| [Liberu Music DAW](projects/music/MUSIC.md)                   |          [22](projects/music/features/README.md) |          [22](projects/music/api/README.md) |          [22](projects/music/filament/README.md) |          [22](projects/music/livewire/README.md) |          [22](projects/music/react/README.md) |          [22](projects/music/vue/README.md) |          [22](projects/music/nextjs/README.md) |          [22](projects/music/nuxt/README.md) |          [22](projects/music/react-native/README.md) |          [22](projects/music/flutter/README.md) |
| [Real Estate](projects/real-estate/REAL-ESTATE.md)            |    [65](projects/real-estate/features/README.md) |    [65](projects/real-estate/api/README.md) |    [65](projects/real-estate/filament/README.md) |    [65](projects/real-estate/livewire/README.md) |    [65](projects/real-estate/react/README.md) |    [65](projects/real-estate/vue/README.md) |    [65](projects/real-estate/nextjs/README.md) |    [65](projects/real-estate/nuxt/README.md) |    [65](projects/real-estate/react-native/README.md) |    [65](projects/real-estate/flutter/README.md) |
| [SAP-style Enterprise Suite](projects/sap/SAP.md)             |            [16](projects/sap/features/README.md) |            [16](projects/sap/api/README.md) |            [16](projects/sap/filament/README.md) |            [16](projects/sap/livewire/README.md) |            [16](projects/sap/react/README.md) |            [16](projects/sap/vue/README.md) |            [16](projects/sap/nextjs/README.md) |            [16](projects/sap/nuxt/README.md) |            [16](projects/sap/react-native/README.md) |            [16](projects/sap/flutter/README.md) |
| [Social Network](projects/social-network/SOCIAL-NETWORK.md)   | [59](projects/social-network/features/README.md) | [59](projects/social-network/api/README.md) | [59](projects/social-network/filament/README.md) | [59](projects/social-network/livewire/README.md) | [59](projects/social-network/react/README.md) | [59](projects/social-network/vue/README.md) | [59](projects/social-network/nextjs/README.md) | [59](projects/social-network/nuxt/README.md) | [59](projects/social-network/react-native/README.md) | [59](projects/social-network/flutter/README.md) |
| [Banking](projects/banking/BANKING.md) | [Modules](projects/banking/core/README.md) | [API](projects/banking/api/README.md) | [Filament](projects/banking/filament/README.md) | [Livewire](projects/banking/livewire/README.md) | [React](projects/banking/react/README.md) | [Vue](projects/banking/vue/README.md) | [Next.js](projects/banking/nextjs/README.md) | [Nuxt](projects/banking/nuxt/README.md) | [React Native](projects/banking/react-native/README.md) | [Flutter](projects/banking/flutter/README.md) |
| [Healthcare](projects/healthcare/HEALTHCARE.md) | [Modules](projects/healthcare/core/README.md) | [API](projects/healthcare/api/README.md) | [Filament](projects/healthcare/filament/README.md) | [Livewire](projects/healthcare/livewire/README.md) | [React](projects/healthcare/react/README.md) | [Vue](projects/healthcare/vue/README.md) | [Next.js](projects/healthcare/nextjs/README.md) | [Nuxt](projects/healthcare/nuxt/README.md) | [React Native](projects/healthcare/react-native/README.md) | [Flutter](projects/healthcare/flutter/README.md) |
| [Music Label](projects/music-label/MUSIC-LABEL.md) | [Modules](projects/music-label/core/README.md) | [API](projects/music-label/api/README.md) | [Filament](projects/music-label/filament/README.md) | [Livewire](projects/music-label/livewire/README.md) | [React](projects/music-label/react/README.md) | [Vue](projects/music-label/vue/README.md) | [Next.js](projects/music-label/nextjs/README.md) | [Nuxt](projects/music-label/nuxt/README.md) | [React Native](projects/music-label/react-native/README.md) | [Flutter](projects/music-label/flutter/README.md) |

## Extended host-layer indexes

These directories establish consistent planning and navigation entry points. Their presence is not proof of a published repository or implemented capability. Consult the [source-verified technology implementation inventory](architecture/TECHNOLOGY-IMPLEMENTATION-STATUS.md) before claiming an adapter or module is implemented.

| Product | Laravel Rust | Laravel Go | Dart Desktop | Dart Mobile |
| --- | --- | --- | --- | --- |
| Accounting | [Index](projects/accounting/laravel-rust/README.md) | [Index](projects/accounting/laravel-go/README.md) | [Index](projects/accounting/dart-desktop/README.md) | [Index](projects/accounting/dart-mobile/README.md) |
| Automation | [Index](projects/automation/laravel-rust/README.md) | [Index](projects/automation/laravel-go/README.md) | [Index](projects/automation/dart-desktop/README.md) | [Index](projects/automation/dart-mobile/README.md) |
| Banking | [Index](projects/banking/laravel-rust/README.md) | [Index](projects/banking/laravel-go/README.md) | [Index](projects/banking/dart-desktop/README.md) | [Index](projects/banking/dart-mobile/README.md) |
| Billing | [Index](projects/billing/laravel-rust/README.md) | [Index](projects/billing/laravel-go/README.md) | [Index](projects/billing/dart-desktop/README.md) | [Index](projects/billing/dart-mobile/README.md) |
| Boilerplate | [Index](projects/boilerplate/laravel-rust/README.md) | [Index](projects/boilerplate/laravel-go/README.md) | [Index](projects/boilerplate/dart-desktop/README.md) | [Index](projects/boilerplate/dart-mobile/README.md) |
| Browser Game | [Index](projects/browser-game/laravel-rust/README.md) | [Index](projects/browser-game/laravel-go/README.md) | [Index](projects/browser-game/dart-desktop/README.md) | [Index](projects/browser-game/dart-mobile/README.md) |
| CMS | [Index](projects/cms/laravel-rust/README.md) | [Index](projects/cms/laravel-go/README.md) | [Index](projects/cms/dart-desktop/README.md) | [Index](projects/cms/dart-mobile/README.md) |
| Control Panel | [Index](projects/control-panel/laravel-rust/README.md) | [Index](projects/control-panel/laravel-go/README.md) | [Index](projects/control-panel/dart-desktop/README.md) | [Index](projects/control-panel/dart-mobile/README.md) |
| CRM | [Index](projects/crm/laravel-rust/README.md) | [Index](projects/crm/laravel-go/README.md) | [Index](projects/crm/dart-desktop/README.md) | [Index](projects/crm/dart-mobile/README.md) |
| Ecommerce | [Index](projects/ecommerce/laravel-rust/README.md) | [Index](projects/ecommerce/laravel-go/README.md) | [Index](projects/ecommerce/dart-desktop/README.md) | [Index](projects/ecommerce/dart-mobile/README.md) |
| Genealogy | [Index](projects/genealogy/laravel-rust/README.md) | [Index](projects/genealogy/laravel-go/README.md) | [Index](projects/genealogy/dart-desktop/README.md) | [Index](projects/genealogy/dart-mobile/README.md) |
| Healthcare | [Index](projects/healthcare/laravel-rust/README.md) | [Index](projects/healthcare/laravel-go/README.md) | [Index](projects/healthcare/dart-desktop/README.md) | [Index](projects/healthcare/dart-mobile/README.md) |
| Liberu Platform | [Index](projects/liberu/laravel-rust/README.md) | [Index](projects/liberu/laravel-go/README.md) | [Index](projects/liberu/dart-desktop/README.md) | [Index](projects/liberu/dart-mobile/README.md) |
| Maintenance | [Index](projects/maintenance/laravel-rust/README.md) | [Index](projects/maintenance/laravel-go/README.md) | [Index](projects/maintenance/dart-desktop/README.md) | [Index](projects/maintenance/dart-mobile/README.md) |
| Music DAW | [Index](projects/music/laravel-rust/README.md) | [Index](projects/music/laravel-go/README.md) | [Index](projects/music/dart-desktop/README.md) | [Index](projects/music/dart-mobile/README.md) |
| Music Label | [Index](projects/music-label/laravel-rust/README.md) | [Index](projects/music-label/laravel-go/README.md) | [Index](projects/music-label/dart-desktop/README.md) | [Index](projects/music-label/dart-mobile/README.md) |
| Real Estate | [Index](projects/real-estate/laravel-rust/README.md) | [Index](projects/real-estate/laravel-go/README.md) | [Index](projects/real-estate/dart-desktop/README.md) | [Index](projects/real-estate/dart-mobile/README.md) |
| SAP | [Index](projects/sap/laravel-rust/README.md) | [Index](projects/sap/laravel-go/README.md) | [Index](projects/sap/dart-desktop/README.md) | [Index](projects/sap/dart-mobile/README.md) |
| Social Network | [Index](projects/social-network/laravel-rust/README.md) | [Index](projects/social-network/laravel-go/README.md) | [Index](projects/social-network/dart-desktop/README.md) | [Index](projects/social-network/dart-mobile/README.md) |

The **Modules** column links each application's framework-neutral module index. Boilerplate publishes 56 canonical foundation feature specifications under `features/` and preserves 12 retained compatibility aliases under `core/` and all adapter layers (68 total). CMS and Real Estate counts exclude non-module `source-index` summary files.

The Liberu platform adds cross-product capabilities under [projects/liberu/features](projects/liberu/features/README.md): [Platform Orchestration](projects/liberu/features/platform-orchestration.md), [Executive Insights](projects/liberu/features/executive-insights.md), [Business Workflow Reconciliation](projects/liberu/features/business-workflow-reconciliation.md), and [Revenue and Care Orchestration](projects/liberu/features/revenue-and-care-orchestration.md), with matching API, Filament, Livewire, React, Vue, Next.js, Nuxt, React Native, Flutter, Laravel Rust, and Laravel Go specifications.

## Presentation and full-stack runtime indexes

These root indexes cover the complete existing module matrix. Select only the runtimes and adapters needed by an application surface.

- [Feature specifications](features/README.md) — framework-neutral domain capability.
- [Module indexes](modules/README.md) · [Generic domain feature scopes](modules/features/README.md) — domain-to-implementation mapping.
- [API modules](modules/api/README.md) — HTTP/API contracts and adapters.
- [Filament implementations](modules/filament/README.md) — administrative and operational UI.
- [Livewire implementations](modules/livewire/README.md) — server-driven Laravel UI.
- [React + Inertia implementations](modules/react/README.md) — React application UI over server Inertia routes (shared by PHP Laravel, Laravel Rust, and Laravel Go).
- [Vue + Inertia implementations](modules/vue/README.md) — Vue application UI over server Inertia routes (shared by PHP Laravel, Laravel Rust, and Laravel Go).
- [Laravel Rust implementations](modules/laravel-rust/README.md) — full-stack Rust (Axum/Tokio/SQLx) hosts reusing Inertia 3 React/Vue frontends.
- [Laravel Go implementations](modules/laravel-go/README.md) — full-stack Go (`net/http`/Chi/pgx) hosts reusing Inertia 3 React/Vue frontends.
- [Next.js implementations](modules/nextjs/README.md) — React SSR/API-consuming applications.
- [Nuxt implementations](modules/nuxt/README.md) — Vue SSR/API-consuming applications.
- [React Native + Expo implementations](modules/react-native/README.md) — iOS and Android clients.
- [Flutter implementations](modules/flutter/README.md) — Flutter clients for mobile and desktop platforms.
- [Dart Desktop implementations](modules/dart-desktop/README.md) · [Dart Mobile implementations](modules/dart-mobile/README.md) — separate native host and pub-package families.

## Operating and contributing

- Read [GETTING-STARTED.md](GETTING-STARTED.md) for the recommended workflow.
- Use [DATABASE.md](standards/DATABASE.md) for migrations, seeders, factories, ownership, and database operations.
- Use [TRANSLATIONS.md](standards/TRANSLATIONS.md) for localization ownership, catalogs, formatting, and RTL behavior.
- Use [deployment documentation](deployment/README.md) for Docker, Kubernetes, web servers, queues, workers, and observability.
- Update the relevant source-of-truth document in the same change as code or contract changes.
- Keep examples safe: never commit secrets, production data, or private identifiers.

## Governance

- [License](LICENSE.md)
- [Contributing](standards/CONTRIBUTING.md)
- [Security policy](architecture/SECURITY.md)
- [Documentation standard](standards/DOCUMENTATION.md)

## Source-backed development references

Use the [observed implementation catalogue](modules/source/README.md) for exact package identities, dependencies, callables, persistence and route sources. Each cloned project now has `DEVELOPMENT.md` and `SOURCE-MAPPING.md` linked from its project README. The [Composer](guides/COMPOSER.md) and [npm](guides/NPM.md) guides cover local updates and publishing; the [Next.js plans](modules/nextjs/README.md) explain the additional React presentation option.

## Presentation implementation guides

[Build a presentation skeleton](guides/presentation/README.md), then follow [Vue/React with Inertia](guides/presentation/INERTIA.md), [Laravel Rust](guides/presentation/LARAVEL-RUST.md), [Laravel Go](guides/presentation/LARAVEL-GO.md), [Nuxt with Vue](guides/presentation/NUXT.md), [Next.js with React](guides/presentation/NEXTJS.md), [React Native/Expo](guides/presentation/REACT-NATIVE.md), [Flutter](guides/presentation/FLUTTER.md), or [Dart mobile/desktop](guides/presentation/DART.md). [Package build and npm publishing](guides/presentation/PACKAGES.md) covers reusable JavaScript releases; the mobile and desktop guides add native packaging and signed store delivery.

## Liberu Music DAW design

The [Music product scope](projects/music/MUSIC.md) covers recording, composition, sound design, mixing, mastering and performance. Its [module index](projects/music/README.md) includes core, API, Filament, Livewire, React/Inertia, Vue/Inertia, Nuxt, Next.js, React Native and Flutter plans, with explicit [native audio runtime boundaries](projects/music/ARCHITECTURE.md).

## Documentation review decisions

The [issue decision record](guides/DOCUMENTATION-ISSUE-RESOLUTIONS.md) explains the standards corrections and Catering boundary, including decisions that still require contract approval.
