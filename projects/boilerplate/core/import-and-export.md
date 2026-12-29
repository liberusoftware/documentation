# Boilerplate: Import and Export domain packages

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#import-and-export). Observed identity: [`liberusoftware/import-export`](../../../modules/source/liberusoftware--import-export.md). This retained spelling maps to `import-export`; it is not another independent module. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Design package identifier:** `module-import-and-export`
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Schemas, mapping, dry runs, validation, queued execution, progress, errors, authorization, and retention.

## Ownership and implementation plan

This package is the authoritative, presentation-neutral implementation of Import and Export. It owns the domain language, invariants, application actions, read models, policies, persistence, events, jobs, contracts, lifecycle, recovery, data classification, and upgrade behavior for this capability.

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

- **Schemas**
- **Mapping**
- **Dry runs**
- **Validation**
- **Queued execution**
- **Progress**
- **Errors**
- **Authorization**
- **Retention**
### Observed domain and transport source evidence

**Observed migration files:** [2026_08_01_050000_create_data_transfers_table.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/import-export/database/migrations/2026_08_01_050000_create_data_transfers_table.php).

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [TransferAuthorizer.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/import-export/src/Contracts/TransferAuthorizer.php) | `public function allowed(string\|int $actorId, string $schema, string $direction): bool` |

### Consuming adapter specifications

- [HTTP API contract](../api/import-and-export.md) · [Filament 5](../filament/import-and-export.md) · [Livewire 4](../livewire/import-and-export.md) · [React + Inertia](../react/import-and-export.md) · [Vue + Inertia](../vue/import-and-export.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/import-and-export.md) · [Next.js](../nextjs/import-and-export.md) · [React Native](../react-native/import-and-export.md) · [Flutter & Dart](../flutter/import-and-export.md)
<!-- core-implementation-plan:end -->
