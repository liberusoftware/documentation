# Liberu engineering standards

This folder contains reusable coding, framework, full-stack runtime, frontend, API, database, localization, testing, and delivery standards. It describes how we implement technology; architectural decisions and ecosystem boundaries remain under [architecture/](../architecture/).

## Technology standards

| Standard                                    | Scope                                                                                     |
| ------------------------------------------- | ----------------------------------------------------------------------------------------- |
| [PHP](PHP.md)                               | PHP 8.5 language, Composer, typing, errors, security, and runtime practices               |
| [PSR](PSR.md)                               | PHP-FIG interoperability and PER Coding Style 2.0 / PSR-12 baseline                       |
| [Pint](PINT.md)                             | Maximum-strictness PHP formatting (`laravel` / `per` presets) and CI enforcement          |
| [Laravel](LARAVEL.md)                       | Laravel 13 application conventions and official framework integrations                    |
| [Laravel Rust](LARAVEL-RUST.md)             | Full-stack Rust (Axum/Tokio/SQLx) hosts and crates reusing Inertia 3 React/Vue frontends  |
| [Laravel Go](LARAVEL-GO.md)                 | Full-stack Go (`net/http`/Chi/pgx) hosts and modules reusing Inertia 3 React/Vue frontends |
| [API](API.md)                               | OpenAPI 3.1, RFC 9457 Problem Details, middleware order, and cross-runtime `/api/v1` parity |
| [Livewire](LIVEWIRE.md)                     | Livewire 4 server-driven interfaces                                                       |
| [Filament](FILAMENT.md)                     | Filament 5 panels, resources, schemas, tables, widgets, and plugins                       |
| [Inertia](INERTIA.md)                       | Inertia 3 server/client bridge shared by PHP Laravel, Laravel Rust, and Laravel Go        |
| [React](REACT.md)                           | React 19.2 presentation packages and Inertia integration                                  |
| [Vue](VUE.md)                               | Vue 3 presentation packages and Inertia integration                                       |
| [Next.js](NEXTJS.md)                        | Independently deployed React App Router applications consuming `/api/v1`                  |
| [Nuxt](NUXT.md)                             | Nuxt 4 SSR and API-consuming Vue applications                                             |
| [React Native](REACT-NATIVE.md)             | React Native and Expo mobile clients                                                      |
| [Flutter](FLUTTER.md)                       | Flutter mobile and desktop clients                                                       |
| [Dart](DART.md)                               | Separate Dart Desktop and Dart Mobile hosts and reusable pub packages                   |
| [Mobile](MOBILE.md)                         | Cross-platform mobile UX, security, offline, and release practices                        |
| [Frontend testing](FRONTEND-TESTING.md)     | Testing JavaScript presentation layers and mobile clients                                 |
| [JavaScript](../technologies/JAVASCRIPT.md) | JavaScript language and browser-runtime standards                                         |
| [TypeScript](../technologies/TYPESCRIPT.md) | TypeScript contracts, strictness, and build standards                                     |

## Design, quality, and delivery standards

- [Progressive delivery](ADOPTION.md) — enterprise-quality behavior with practical personal and SME operating profiles.
- [Guidelines](GUIDELINES.md) — daily coding, review, naming, security, and documentation rules.
- [Database](DATABASE.md) — schema ownership, migrations, seeders, factories, indexes, backups, and restore safety.
- [Translations](TRANSLATIONS.md) — localization ownership, catalogs, formatting, and RTL behavior.
- [Themes](THEMES.md) — technology-neutral design tokens, theme adapters, module default views, assets, and accessibility.
- [Testing](TESTING.md) — test ownership, quality gates, 100% greenfield / 80% extraction coverage policy, compatibility, and CI evidence.
- [Documentation](DOCUMENTATION.md) — documentation ownership, structure, examples, and maintenance.
- [Implementation evidence](IMPLEMENTATION-EVIDENCE.md) — trace behavior and verification across technology boundaries.
- [CI](CI.md) — workflow security, bare SemVer release triggers, and deployment gates.
- [Contributing](CONTRIBUTING.md) — contribution workflow and engineering quality gates.

## Application building blocks

Use the following focused standards when designing a module or host feature:

| Area                     | Standard                                                                                                                          |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------- |
| Domain and object design | [Object-oriented programming](OBJECT-ORIENTED-PROGRAMMING.md) · [Domain-driven design patterns](DOMAIN-DRIVEN-DESIGN-PATTERNS.md) |
| Application boundaries   | [Services](SERVICES.md) · [Contracts](CONTRACTS.md) · [Classes](CLASSES.md) · [Concerns](CONCERNS.md)                             |
| HTTP and presentation    | [Controllers](CONTROLLERS.md) · [API standard](API.md) · [API architecture](../architecture/API.md) · [Views](VIEWS.md) · [Blade](BLADE.md) |
| Async and operations     | [Jobs](JOBS.md) · [Queues](QUEUES.md)                                                                                             |
| Persistence and i18n     | [Models](MODELS.md) · [Database](DATABASE.md) · [Translations](TRANSLATIONS.md)                                                   |

## Version policy

Use the latest stable releases supported by the ecosystem and the application lockfile. At this baseline the standards target PHP 8.5, Laravel 13, Rust stable (Edition 2024), Go 1.24+, Livewire 4, Filament 5, React 19.2, Inertia 3, Vue 3, Nuxt 4, Node.js 22+, and TypeScript. Patch releases are resolved through lockfiles and verified in CI; a version change requires review of the affected standard and compatibility matrix.

## Official references

- [PHP](https://www.php.net/docs.php) · [Composer](https://getcomposer.org/doc/) · [Rust](https://doc.rust-lang.org/) · [Go](https://go.dev/doc/) · [Dart](https://dart.dev/)
- [Laravel](https://laravel.com/docs/13.x) · [Livewire](https://livewire.laravel.com/docs) · [Filament](https://filamentphp.com/docs/5.x)
- [Inertia](https://inertiajs.com/docs/v3) · [React](https://react.dev/) · [Vue](https://vuejs.org/) · [Next.js](https://nextjs.org/docs) · [Nuxt](https://nuxt.com/docs/4.x)
- [React Native](https://reactnative.dev/docs/getting-started) · [Expo](https://docs.expo.dev/) · [Flutter](https://docs.flutter.dev/)
- [PHP-FIG](https://www.php-fig.org/psr/) · [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0) · [TypeScript](https://www.typescriptlang.org/docs/) · [MDN JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
