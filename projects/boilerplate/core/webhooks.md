# Boilerplate: Webhooks domain packages

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#webhooks). Observed identity: [`liberusoftware/webhooks`](../../../modules/source/liberusoftware--webhooks.md). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Design package identifier:** `module-webhooks`
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Endpoint registration, signing, delivery attempts, retries, replay, event filtering, and logs.

## Ownership and implementation plan

This package is the authoritative, presentation-neutral implementation of Webhooks. It owns the domain language, invariants, application actions, read models, policies, persistence, events, jobs, contracts, lifecycle, recovery, data classification, and upgrade behavior for this capability.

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

- **Endpoint registration**
- **Signing**
- **Delivery attempts**
- **Retries**
- **Replay**
- **Event filtering**
- **Logs**
### Observed domain and transport source evidence

**Observed migration files:** [2026_08_01_030000_create_webhook_tables.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/webhooks/database/migrations/2026_08_01_030000_create_webhook_tables.php).

### Consuming adapter specifications

- [HTTP API contract](../api/webhooks.md) · [Filament 5](../filament/webhooks.md) · [Livewire 4](../livewire/webhooks.md) · [React + Inertia](../react/webhooks.md) · [Vue + Inertia](../vue/webhooks.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/webhooks.md) · [Next.js](../nextjs/webhooks.md) · [React Native](../react-native/webhooks.md) · [Flutter & Dart](../flutter/webhooks.md)
<!-- core-implementation-plan:end -->
