# Liberu Health — Application Repository Plan

## Repository principles
Follow [Liberu repository architecture](../../architecture/REPOSITORIES.md) and [technology wayfinder conventions](../IMPLEMENTATION-WAYFINDERS.md). Product hosts are application composition roots. Reusable domain capabilities and presentation adapters remain separate repositories and are intentionally excluded from this initial provisioning phase.

Use healthcare as the initial platform slug. The first application is Liberu Clinical; further independently deployable products can receive separate project slugs after the first clinical boundary and shared contracts are stable.

## Provisioned application hosts
| Host | Repository | Purpose |
| --- | --- | --- |
| Laravel Filament | [project-healthcare-laravel-php-filament](https://github.com/liberusoftware/project-healthcare-laravel-php-filament) | Initial Liberu Clinical operations host |
| Laravel API | [project-healthcare-laravel-api](https://github.com/liberusoftware/project-healthcare-laravel-api) | Shared backend for independent clients |
| Laravel Inertia React | [project-healthcare-laravel-inertia-react](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react) | React clinician/operations workspace |
| Laravel Inertia Vue | [project-healthcare-laravel-inertia-vue](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue) | Vue clinician/operations workspace |
| Laravel Rust | [project-healthcare-laravel-rust](https://github.com/liberusoftware/project-healthcare-laravel-rust) | Axum/Tokio/SQLx host with Filament Rust + Inertia 3 frontend reuse |
| Laravel Go | [project-healthcare-laravel-go](https://github.com/liberusoftware/project-healthcare-laravel-go) | net/http/Chi/pgx host with Filament Go + Inertia 3 frontend reuse |
| Next.js React | [project-healthcare-next-react](https://github.com/liberusoftware/project-healthcare-next-react) | Independent React web application |
| Nuxt Vue | [project-healthcare-nuxt-vue](https://github.com/liberusoftware/project-healthcare-nuxt-vue) | Independent Vue SSR application |
| React Native Expo | [project-healthcare-mobile-react](https://github.com/liberusoftware/project-healthcare-mobile-react) | iOS/Android React Native client |
| Flutter mobile | [project-healthcare-mobile-flutter](https://github.com/liberusoftware/project-healthcare-mobile-flutter) | iOS/Android Flutter client |
| Dart mobile | [project-healthcare-dart-mobile](https://github.com/liberusoftware/project-healthcare-dart-mobile) | Separately versioned Dart mobile host |
| Dart desktop | [project-healthcare-dart-desktop](https://github.com/liberusoftware/project-healthcare-dart-desktop) | Desktop operations/workstation host |

Livewire is a presentation technology within the Laravel/Filament host unless a future decision establishes a separately deployable application. It is not an additional product repository by default.

## Provisioning order
1. Create canonical healthcare Filament host from the approved Liberu Laravel/Filament boilerplate.
2. Create API backend and define OpenAPI contract before independent clients begin.
3. Create React and Vue Inertia hosts if parallel web experiences are required.
4. Provision Rust and Go hosts from their respective boilerplates; prove contract parity before production selection.
5. Provision Next.js/Nuxt and mobile/desktop clients only when their user journeys and release owners are approved.

## Repository metadata
Each host includes product README, scope and technology links, license/security policy, CODEOWNERS, contribution guidance, issue templates, CI, dependency and secret scanning, SBOM, release notes, support policy and deployment/runbook references.

Do not create module repositories in this phase. Do not create empty technology hosts solely to inflate the matrix: provision a host when an accountable use case, owner, baseline and release plan exist.
