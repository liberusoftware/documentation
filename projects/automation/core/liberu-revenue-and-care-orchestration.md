# Automation: Liberu Revenue And Care Orchestration Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#liberu-revenue-and-care-orchestration). Observed identity: [`liberusoftware/liberu-revenue-and-care-orchestration`](../../../modules/source/liberusoftware--liberu-revenue-and-care-orchestration.md). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Package contract

**Design package identifier:** `module-automation-liberu-revenue-and-care-orchestration`
**Domain specification:** [Liberu Revenue And Care Orchestration](../features/liberu-revenue-and-care-orchestration.md)
**Target:** Laravel 13, PHP 8.5, Composer 2, Pest 5

This package is the authoritative, provider-neutral implementation of Liberu Revenue And Care Orchestration. It owns domain behavior and data; optional API, Filament, Livewire, React, Vue, and Nuxt packages translate its public contracts for their surfaces.

## Shared implementation standards

Reusable domain-driven design, Laravel, persistence, authorization, tenancy, security, testing, observability, and release requirements are defined in the [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md).

This module document is reserved for capability-specific aggregates, schemas, invariants, lifecycle transitions, commands, queries, events, integration contracts, and observed source evidence. Mark unverified design as proposed; do not infer implementation from a feature name.
## Public boundary and adapters

Expose only stable contracts, actions, queries, events, resource data, and capability metadata needed by consumers. Keep provider SDKs, credentials, webhook mappings, and provider identifiers in separate adapter packages. Presentation packages may add validation at their boundary, but the core revalidates invariants and authorization and remains free of presentation dependencies.

## Verification and delivery plan

- Use unit tests for value objects, entities, aggregates, policies, and pure rules; feature/integration tests for actions, persistence, validation, tenancy, events, jobs, commands, migrations, upgrades, and recovery; and shared contract tests for adapters.
- Add architecture tests for forbidden App classes, private cross-module access, provider leakage, presentation dependencies, and dependency cycles. Test empty installs, supported upgrades, rollback policy, representative host composition, and compatibility across the declared Laravel/PHP/database matrix.
- Run the independent repository's Pest 5 suite through Composer scripts and the shared package testbench. Generate meaningful coverage, static-analysis, security, documentation/link, and performance evidence; coverage complements risk-based assertions and never replaces them.
- Release with Composer metadata, module manifest, service provider, changelog, migration notes, README, compatibility matrix, runbook, and safe install/enable/disable/upgrade/uninstall behavior. Disabling or removal never silently deletes user data.

<!-- core-implementation-plan:start -->
## Module features, domain aspects, and source architecture

### Feature and domain aspect implementation matrix

| Feature / aspect | Domain model & invariant ownership | Application action, query, persistence & event contract |
| --- | --- | --- |
| **Liberu revenue and care orchestration** | Model `liberu revenue and care orchestration` with explicit value objects, state transitions, and invariant guards inside the domain boundary. | Provide a dedicated application action/query, enforce policy and tenant context, persist inside module-owned tables, and publish post-commit events. |
| **Liberu revenue and care orchestration lifecycle** | Model `liberu revenue and care orchestration lifecycle` with explicit value objects, state transitions, and invariant guards inside the domain boundary. | Provide a dedicated application action/query, enforce policy and tenant context, persist inside module-owned tables, and publish post-commit events. |

### Observed domain and transport source evidence

**Observed migration files:** [2026_08_24_010000_create_liberu_care_plans_table.php](https://github.com/liberusoftware/project-automation-laravel-filament/blob/68e5f07a67041f8438530c71bc86515cbd11da70/modules/liberu-revenue-and-care-orchestration/database/migrations/2026_08_24_010000_create_liberu_care_plans_table.php).

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [CreateCarePlan.php](https://github.com/liberusoftware/project-automation-laravel-filament/blob/68e5f07a67041f8438530c71bc86515cbd11da70/modules/liberu-revenue-and-care-orchestration/src/Actions/CreateCarePlan.php) | `public function execute(array $attributes): CarePlan` |
| [TransitionCarePlan.php](https://github.com/liberusoftware/project-automation-laravel-filament/blob/68e5f07a67041f8438530c71bc86515cbd11da70/modules/liberu-revenue-and-care-orchestration/src/Actions/TransitionCarePlan.php) | `public function execute(CarePlan $record, LifecycleStatus $to): CarePlan` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [CarePlan.php](https://github.com/liberusoftware/project-automation-laravel-filament/blob/68e5f07a67041f8438530c71bc86515cbd11da70/modules/liberu-revenue-and-care-orchestration/src/Models/CarePlan.php) | `tenant_id`, `idempotency_key`, `name`, `status`, `metadata` |

### Consuming adapter specifications

- [HTTP API contract](../api/liberu-revenue-and-care-orchestration.md) · [Filament 5](../filament/liberu-revenue-and-care-orchestration.md) · [Livewire 4](../livewire/liberu-revenue-and-care-orchestration.md) · [React + Inertia](../react/liberu-revenue-and-care-orchestration.md) · [Vue + Inertia](../vue/liberu-revenue-and-care-orchestration.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/liberu-revenue-and-care-orchestration.md) · [Next.js](../nextjs/liberu-revenue-and-care-orchestration.md) · [React Native](../react-native/liberu-revenue-and-care-orchestration.md) · [Flutter & Dart](../flutter/liberu-revenue-and-care-orchestration.md)
<!-- core-implementation-plan:end -->
