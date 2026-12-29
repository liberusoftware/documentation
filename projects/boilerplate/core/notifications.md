# Boilerplate: Notifications domain packages

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#notifications). Observed identity: [`liberusoftware/notifications`](../../../modules/source/liberusoftware--notifications.md). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Design package identifier:** `module-notifications`
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Templates, channels, preferences, inbox, delivery status, retries, quiet hours, and localization.

## Ownership and implementation plan

This package is the authoritative, presentation-neutral implementation of Notifications. It owns the domain language, invariants, application actions, read models, policies, persistence, events, jobs, contracts, lifecycle, recovery, data classification, and upgrade behavior for this capability.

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

- **Templates**
- **Channels**
- **Preferences**
- **Inbox**
- **Delivery status**
- **Retries**
- **Quiet hours**
- **Localization**
### Observed domain and transport source evidence

**Observed migration files:** [2026_08_01_010000_create_notification_foundation_tables.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/notifications/database/migrations/2026_08_01_010000_create_notification_foundation_tables.php) · [2026_08_01_064000_create_notification_templates_and_inbox.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/notifications/database/migrations/2026_08_01_064000_create_notification_templates_and_inbox.php).

### Consuming adapter specifications

- [HTTP API contract](../api/notifications.md) · [Filament 5](../filament/notifications.md) · [Livewire 4](../livewire/notifications.md) · [React + Inertia](../react/notifications.md) · [Vue + Inertia](../vue/notifications.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/notifications.md) · [Next.js](../nextjs/notifications.md) · [React Native](../react-native/notifications.md) · [Flutter & Dart](../flutter/notifications.md)
<!-- core-implementation-plan:end -->
