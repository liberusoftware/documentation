# Installation and project selection

This guide helps you choose a Liberu project, download it from GitHub, install dependencies, and select the modules and interface technology you need.

For the documentation tour, see [GETTING-STARTED.md](GETTING-STARTED.md). For the complete solution catalogue, see [TECHNOLOGIES.md](TECHNOLOGIES.md).

## 1. Choose a project

Liberu application repositories are published under the [liberusoftware](https://github.com/liberusoftware) GitHub organization. Each repository README and lock file is authoritative for exact requirements.

| Project        | GitHub repository                                                                  | Scope and module indexes                                                                                                                                   |
| -------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Boilerplate    | [project-boilerplate-laravel-filament](https://github.com/liberusoftware/project-boilerplate-laravel-filament)       | [Foundation](projects/boilerplate/BOILERPLATE.md)                                                                                                          |
| Accounting     | [project-accounting-erp-laravel-filament](https://github.com/liberusoftware/project-accounting-erp-laravel-filament) | [Scope](projects/accounting/ACCOUNTING.md) · [Features](projects/accounting/features/README.md) · [API](projects/accounting/api/README.md)                 |
| Automation     | [project-automation-laravel-filament](https://github.com/liberusoftware/project-automation-laravel-filament)         | [Scope](projects/automation/AUTOMATION.md) · [Features](projects/automation/features/README.md) · [API](projects/automation/api/README.md)                 |
| Billing        | [project-billing-laravel-filament](https://github.com/liberusoftware/project-billing-laravel-filament)               | [Scope](projects/billing/BILLING.md) · [Features](projects/billing/features/README.md) · [API](projects/billing/api/README.md)                             |
| Browser Game   | [project-browser-game-laravel-filament](https://github.com/liberusoftware/project-browser-game-laravel-filament)     | [Scope](projects/browser-game/BROWSER-GAME.md) · [Features](projects/browser-game/features/README.md) · [API](projects/browser-game/api/README.md)         |
| CMS            | [project-cms-laravel-filament](https://github.com/liberusoftware/project-cms-laravel-filament)                       | [Scope](projects/cms/CMS.md) · [Features](projects/cms/features/README.md) · [API](projects/cms/api/README.md)                                             |
| Control Panel  | [project-control-panel-laravel-filament](https://github.com/liberusoftware/project-control-panel-laravel-filament)   | [Scope](projects/control-panel/CONTROL-PANEL.md) · [Features](projects/control-panel/features/README.md) · [API](projects/control-panel/api/README.md)     |
| CRM            | [project-crm-laravel-filament](https://github.com/liberusoftware/project-crm-laravel-filament)                       | [Scope](projects/crm/CRM.md) · [Features](projects/crm/features/README.md) · [API](projects/crm/api/README.md)                                             |
| Ecommerce      | [project-ecommerce-laravel-filament](https://github.com/liberusoftware/project-ecommerce-laravel-filament)           | [Scope](projects/ecommerce/ECOMMERCE.md) · [Features](projects/ecommerce/features/README.md) · [API](projects/ecommerce/api/README.md)                     |
| Genealogy      | [project-genealogy-laravel-filament](https://github.com/liberusoftware/project-genealogy-laravel-filament)           | [Scope](projects/genealogy/GENEALOGY.md) · [Features](projects/genealogy/features/README.md) · [API](projects/genealogy/api/README.md)                     |
| Maintenance    | [project-maintenance-laravel-filament](https://github.com/liberusoftware/project-maintenance-laravel-filament)       | [Scope](projects/maintenance/MAINTENANCE.md) · [Features](projects/maintenance/features/README.md) · [API](projects/maintenance/api/README.md)             |
| Real Estate    | [project-real-estate-laravel-filament](https://github.com/liberusoftware/project-real-estate-laravel-filament)       | [Scope](projects/real-estate/REAL-ESTATE.md) · [Features](projects/real-estate/features/README.md) · [API](projects/real-estate/api/README.md)             |
| Enterprise SAP | [project-enterprise-sap-laravel-filament](https://github.com/liberusoftware/project-enterprise-sap-laravel-filament) | [Scope](projects/sap/SAP.md) · [Current foundation](projects/sap/SOURCE-APPLICATION.md) · [Development](projects/sap/DEVELOPMENT.md) |
| Social Network | [project-social-network-laravel-filament](https://github.com/liberusoftware/project-social-network-laravel-filament) | [Scope](projects/social-network/SOCIAL-NETWORK.md) · [Features](projects/social-network/features/README.md) · [API](projects/social-network/api/README.md) |
| Liberu Music DAW | [project-music-daw-laravel-filament](https://github.com/liberusoftware/project-music-daw-laravel-filament) | [Scope](projects/music/MUSIC.md) · [Features](projects/music/features/README.md) · [API](projects/music/api/README.md) |
| Liberu Platform | [project-liberu-official-laravel-filament](https://github.com/liberusoftware/project-liberu-official-laravel-filament) | [Scope](projects/LIBERU.md) · [Features](projects/liberu/features/README.md) · [API](projects/liberu/api/README.md) |

The organization’s [repositories page](https://github.com/orgs/liberusoftware/repositories) is the current catalogue. The SAP application is a foundation host; its proposed enterprise business domains are distinct from verified implementation. Liberu cross-product orchestration remains a composition/planning scope. The [complete source inventory](architecture/SOURCE-INVENTORY.md) records the 14 observed application repositories.

For those planning scopes, begin with [Liberu platform](projects/LIBERU.md) or [SAP-style Enterprise Suite](projects/sap/SAP.md), then use their [core](projects/liberu/core/README.md) or [core](projects/sap/core/README.md), [feature](projects/liberu/features/README.md) or [feature](projects/sap/features/README.md), and adapter indexes before selecting a host application.

## 2. Choose modules and interfaces

Start with the framework-neutral feature specification, then add only the matching adapters required by the application.

For each selected feature, identify its actual core package through the project source map and `composer.json`. A `module-{...}` design identifier is not necessarily the Composer identity or a released package. Add only the adapters required by the chosen surfaces, including API, Filament, Livewire, React/Inertia, Vue/Inertia, Next.js, Nuxt or mobile. JavaScript packages need their own verified npm identity; Dart packages follow their own metadata. Core packages own domain rules, persistence, policies, events, jobs, and contracts; adapters must not duplicate them.

| Need                    | Index                                                                                       | Standard                                                      |
| ----------------------- | ------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Domain capabilities     | [Feature specifications](features/README.md) · [Module indexes](modules/features/README.md) | [Modules architecture](architecture/MODULES.md)               |
| HTTP/API contracts      | [API implementations](modules/api/README.md)                                                | [API architecture](architecture/API.md)                       |
| Administration          | [Filament implementations](modules/filament/README.md)                                      | [Filament](standards/FILAMENT.md)                             |
| Server-driven UI        | [Livewire implementations](modules/livewire/README.md)                                      | [Livewire](standards/LIVEWIRE.md)                             |
| React application UI    | [React + Inertia implementations](modules/react/README.md)                                  | [React](standards/REACT.md) · [Inertia](standards/INERTIA.md) |
| Vue application UI      | [Vue + Inertia implementations](modules/vue/README.md)                                      | [Vue](standards/VUE.md) · [Inertia](standards/INERTIA.md)     |
| Full-stack Rust + Inertia | [Laravel Rust implementations](modules/laravel-rust/README.md)                            | [Laravel Rust](standards/LARAVEL-RUST.md) · [Inertia](standards/INERTIA.md) |
| Full-stack Go + Inertia | [Laravel Go implementations](modules/laravel-go/README.md)                                  | [Laravel Go](standards/LARAVEL-GO.md) · [Inertia](standards/INERTIA.md) |
| Vue SSR/API application | [Nuxt implementations](modules/nuxt/README.md)                                              | [Nuxt](standards/NUXT.md)                                     |
| React SSR/API application | [Next.js implementations](modules/nextjs/README.md)                                       | [Next.js](standards/NEXTJS.md)                                |

The same module may have API, Filament, Livewire, React, Vue, Nuxt, React Native, and Flutter adapters. Each adapter presents only its matching module and never duplicates its domain rules or private data. Mobile installations must also follow [mobile architecture](architecture/MOBILE.md), including credential storage, offline policy, device permissions, release signing, and supported OS documentation.

Choose an [adoption profile](architecture/ADOPTION.md) before selecting infrastructure. Personal installations can use a single host and the simplest supported queue/storage setup; SMEs should add staging, supervised workers, managed data services, monitoring, and restore tests; enterprise installations add centralized identity, HA/DR, immutable audit, SLOs, and formal release controls. The security, authorization, migration, backup, and recovery baseline remains the same in every profile.

## 3. Prerequisites

Confirm the selected project README and CI matrix before installing. The current Liberu baseline is:

- PHP 8.5 and Composer 2 (for Laravel PHP hosts)
- Rust stable (Edition 2024, pinned via `rust-toolchain.toml`) and Cargo (for [Laravel Rust](guides/presentation/LARAVEL-RUST.md) hosts)
- Go 1.24+ (pinned via `go.mod`) (for [Laravel Go](guides/presentation/LARAVEL-GO.md) hosts)
- Laravel 13
- Node.js 22+ and the project’s locked package manager
- Filament 5 and Livewire 4 where selected
- React 19.2 + Inertia 3, Vue 3 + Inertia 3, Nuxt 4, or a compatible Next.js/React application where selected
- A supported database, cache/queue backend, mail transport, and filesystem

Read [PHP](standards/PHP.md), [Laravel](standards/LARAVEL.md), [Database](standards/DATABASE.md), and [technology references](technologies/README.md) for detail.

Also review [core module implementation](modules/core/README.md), [security policy](architecture/SECURITY.md), [tenancy](architecture/TENANCY.md), [teams](architecture/TEAMS.md), [policies](architecture/POLICY.md), [testing](standards/TESTING.md), and [progressive delivery](standards/ADOPTION.md) before production use.

## 4. Download and install

Replace REPOSITORY_URL with one of the GitHub repositories above:

```bash
git clone REPOSITORY_URL application
cd application
cp .env.example .env
composer install
php artisan key:generate
```

Configure database, cache, queue, mail, OAuth, storage, and application URL values in the .env file. Never commit credentials, tokens, or production data.

Run the project’s documented database setup:

```bash
php artisan migrate
php artisan db:seed
```

Only run seeders documented by the selected project in a shared or production environment. Review [Database](standards/DATABASE.md) for migrations, seeders, factories, backfills, rollback, and restore rules.

Build frontend assets when required:

```bash
npm ci
npm run build
```

Run the project’s verification commands:

```bash
php artisan test
```

Use the selected project’s `DEVELOPMENT.md` for actual root scripts and `SOURCE-MAPPING.md` for package identities and implementation references. A root Composer `test` script is not universal; run the runner declared by that checkout. Follow its README for workers, Horizon, Reverb, scheduled tasks, storage links, local services and environment-specific commands. See the [Composer](guides/COMPOSER.md) and [npm](guides/NPM.md) lifecycle guides for project-clone updates and publishing.

For a personal or first-time installation, complete the smallest path first: install dependencies, configure one supported database, run migrations, create an account, verify one core module workflow, confirm authorization, export or back up the data, and record how to restore it. Do not enable optional integrations until the base workflow is verified.

## 5. Select the frontend technology

Choose one primary application UI approach for a given surface:

- **Filament:** administrative panels and operational dashboards; read [standards/FILAMENT.md](standards/FILAMENT.md).
- **Livewire:** server-driven interaction with minimal client application code; read [standards/LIVEWIRE.md](standards/LIVEWIRE.md).
- **React + Inertia:** React components with Laravel-owned routing, authorization, and page props; read [standards/REACT.md](standards/REACT.md) and [standards/INERTIA.md](standards/INERTIA.md).
- **Vue + Inertia:** Vue SFCs with Laravel-owned routing, authorization, and page props; read [standards/VUE.md](standards/VUE.md) and [standards/INERTIA.md](standards/INERTIA.md).
- **Nuxt:** independently SSR-rendered/API-consuming Vue applications with file-based routing and deliberate server/BFF boundaries; read [standards/NUXT.md](standards/NUXT.md).

Themes are technology-neutral and selected separately. Read [standards/THEMES.md](standards/THEMES.md) before adding assets, tokens, layouts, or presentation overrides.

## 6. Verify and recover safely

Before production, verify migrations, seed data, queues, mail, storage, OAuth callbacks, health checks, authorization, team/tenant isolation, frontend builds, and backups. Use [Testing](standards/TESTING.md), [deployment](deployment/README.md), and [security policy](architecture/SECURITY.md).

For enterprise operation, additionally verify the compatibility matrix, locked reproducible install, protected environments, dependency/security scans, audit retention, SLO dashboards, queue saturation, failover or restore objectives, incident runbooks, migration rollback limits, and a representative end-to-end user journey. See [CI](standards/CI.md), [Repositories](architecture/REPOSITORIES.md), and [progressive delivery](standards/ADOPTION.md).

If installation fails, preserve the error and version information, correct the dependency or configuration issue, and rerun from a clean working tree. Remove only failed disposable application state; never delete shared or production data as a troubleshooting shortcut.

## Related indexes

- [Getting started](GETTING-STARTED.md)
- [Technology and solution map](TECHNOLOGIES.md)
- [Architecture index](architecture/README.md)
- [Core module index](modules/core/README.md)
- [Adoption profiles](architecture/ADOPTION.md) · [Security](architecture/SECURITY.md) · [Policy](architecture/POLICY.md)
- [Standards index](standards/README.md)
- [Technology references](technologies/README.md)
- [Deployment index](deployment/README.md)
- [Contributing](standards/CONTRIBUTING.md)

## Source-backed presentation selection

Use the [Next.js module plans](modules/nextjs/README.md) and [shared adapter registry](modules/nextjs/OWNERSHIP.md) when selecting API-consuming React presentation. Shared React primitives can serve Inertia and Next.js, while their routing/session/form boundaries remain distinct. Confirm owning API and source-variant compatibility before adopting any planned adapter.

## Build the selected presentation

After the Laravel foundation works, follow the [presentation implementation runbooks](guides/presentation/README.md) for application skeletons, Vue/React with Inertia, Nuxt, Next.js, React Native/Expo and Flutter. Use the [package build and npm publication guide](guides/presentation/PACKAGES.md) for reusable JavaScript libraries; the mobile guides cover Dart/pub and signed device releases.
