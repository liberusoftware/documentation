# Accounting: Accounting Customer Portal Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#accounting-customer-portal). Observed identity: [`liberusoftware/module-accounting-customer-portal`](../../../modules/source/liberusoftware--module-accounting-customer-portal.md). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Package contract

**Design package identifier:** `module-accounting-accounting-customer-portal`
**Domain specification:** [Accounting Customer Portal](../features/accounting-customer-portal.md)
**Target:** Laravel 13, PHP 8.5, Composer 2, Pest 5

This package is the authoritative, provider-neutral implementation of Accounting Customer Portal. It owns domain behavior and data; optional API, Filament, Livewire, React, Vue, and Nuxt packages translate its public contracts for their surfaces.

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
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Estimates**
- **Invoices**
- **Credits**
- **Statements**
- **Payment links**
- **Payment history**
- **Disputes**
- **Documents**
- **Communication preferences**
### Observed domain and transport source evidence

**Observed migration files:** [2026_08_29_000015_create_accounting_customer_portal_tables.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-customer-portal/database/migrations/2026_08_29_000015_create_accounting_customer_portal_tables.php).

| Observed core query | Public method signatures |
| --- | --- |
| [CustomerPortalQuery.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-customer-portal/src/Queries/CustomerPortalQuery.php) | `public function forTeam(int $teamId): Collection`<br>`public function forCustomer(int $teamId, string $customerId): Collection` |

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [CreateCustomerPortalRecord.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-customer-portal/src/Actions/CreateCustomerPortalRecord.php) | `public function handle(array $attributes): CustomerPortalRecord` |
| [PublishCustomerPortalRecord.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-customer-portal/src/Actions/PublishCustomerPortalRecord.php) | `public function handle(CustomerPortalRecord $record): CustomerPortalRecord` |
| [ResolveCustomerPortalDispute.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-customer-portal/src/Actions/ResolveCustomerPortalDispute.php) | `public function handle(CustomerPortalRecord $record, array $resolution): CustomerPortalRecord` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [CustomerPortalRecord.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-customer-portal/src/Models/CustomerPortalRecord.php) | `team_id`, `customer_id`, `type`, `reference`, `status`, `currency`, `amount`, `payload`, `metadata`, `published_at` |

### Consuming adapter specifications

- [HTTP API contract](../api/accounting-customer-portal.md) · [Filament 5](../filament/accounting-customer-portal.md) · [Livewire 4](../livewire/accounting-customer-portal.md) · [React + Inertia](../react/accounting-customer-portal.md) · [Vue + Inertia](../vue/accounting-customer-portal.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/accounting-customer-portal.md) · [Next.js](../nextjs/accounting-customer-portal.md) · [React Native](../react-native/accounting-customer-portal.md) · [Flutter & Dart](../flutter/accounting-customer-portal.md)
<!-- core-implementation-plan:end -->
