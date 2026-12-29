# Boilerplate: Application Core domain packages

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#application-core). Observed identity: [`liberusoftware/application`](../../../modules/source/liberusoftware--application.md). This retained spelling maps to `application`; it is not another independent module. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Design package identifier:** `module-application-core`
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Environment validation, application metadata, health/readiness, maintenance mode, identifiers, clocks, and shared service contracts.

## Ownership and implementation plan

This package is the authoritative, presentation-neutral implementation of Application Core. It owns the domain language, invariants, application actions, read models, policies, persistence, events, jobs, contracts, lifecycle, recovery, data classification, and upgrade behavior for this capability.

- Model the bounded context with explicit aggregates, entities, value objects, enums, and lifecycle states; reject invalid transitions inside the domain boundary.
- Expose typed actions for mutations and purpose-built queries for reads. Keep Eloquent models as persistence mappings and never expose private tables to other modules.
- Enforce authorization, tenant/team context, ownership, consent, and field sensitivity consistently across HTTP, UI, console, queue, export, search, notification, and bulk paths.
- Own migrations, constraints, indexes, factories, seeders, retention, export, deletion, configuration, events, jobs, and safe enable/disable/upgrade behavior.
- Make asynchronous work idempotent, retryable, observable, and safe to replay; dispatch local events after commit and document compensation for distributed work.

## Verification and consumer contract

Test domain rules, actions, policies, validation, persistence, tenancy, events, jobs, commands, migrations, upgrades, security, failure recovery, and representative host composition. Add architecture tests for presentation coupling, provider leakage, private cross-module access, and dependency cycles.

API, Filament, Livewire, React, Vue, and Nuxt consumers use only this package's public contracts. See [DDD patterns](../../../standards/DOMAIN-DRIVEN-DESIGN-PATTERNS.md) and [testing](../../../standards/TESTING.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Environment validation**
- **Application metadata**
- **Health/readiness**
- **Maintenance mode**
- **Identifiers**
- **Clocks**
- **Shared service contracts**
### Observed domain and transport source evidence

**Observed migration files:** [0001_01_01_000001_create_cache_table.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/application/database/migrations/0001_01_01_000001_create_cache_table.php) · [0001_01_01_000002_create_jobs_table.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/application/database/migrations/0001_01_01_000002_create_jobs_table.php) · [2019_09_15_000010_create_tenants_table.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/application/database/migrations/2019_09_15_000010_create_tenants_table.php).

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [Clock.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/application/src/Contracts/Clock.php) | `public function now(): \DateTimeImmutable` |
| [IdentifierFactory.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/application/src/Contracts/IdentifierFactory.php) | `public function make(): string` |

### Consuming adapter specifications

- [HTTP API contract](../api/application-core.md) · [Filament 5](../filament/application-core.md) · [Livewire 4](../livewire/application-core.md) · [React + Inertia](../react/application-core.md) · [Vue + Inertia](../vue/application-core.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/application-core.md) · [Next.js](../nextjs/application-core.md) · [React Native](../react-native/application-core.md) · [Flutter & Dart](../flutter/application-core.md)
<!-- core-implementation-plan:end -->
