# Accounting: Accounting Payroll Liabilities Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#accounting-payroll-liabilities). Observed identity: [`liberusoftware/module-accounting-payroll-liabilities`](../../../modules/source/liberusoftware--module-accounting-payroll-liabilities.md). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Package contract

**Design package identifier:** `module-accounting-accounting-payroll-liabilities`
**Domain specification:** [Accounting Payroll Liabilities](../features/accounting-payroll-liabilities.md)
**Target:** Laravel 13, PHP 8.5, Composer 2, Pest 5

This package is the authoritative, provider-neutral implementation of Accounting Payroll Liabilities. It owns domain behavior and data; optional API, Filament, Livewire, React, Vue, and Nuxt packages translate its public contracts for their surfaces.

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

- **Agency/payee balances**
- **Due dates**
- **Payments**
- **Allocations**
- **Exceptions**
- **Reconciliation**
### Observed domain and transport source evidence

**Observed migration files:** [2026_08_26_000600_create_accounting_payroll_liabilities_table.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-payroll-liabilities/database/migrations/2026_08_26_000600_create_accounting_payroll_liabilities_table.php).

| Observed core query | Public method signatures |
| --- | --- |
| [PayrollLiabilitySummary.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-payroll-liabilities/src/Queries/PayrollLiabilitySummary.php) | `public function forTeam(?int $teamId = null): array` |

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [AllocatePayrollLiability.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-payroll-liabilities/src/Actions/AllocatePayrollLiability.php) | `public function handle(PayrollLiability $liability, float $amount, string $allocationRef): PayrollLiability` |
| [RecordPayrollLiability.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-payroll-liabilities/src/Actions/RecordPayrollLiability.php) | `public function handle(array $attributes): PayrollLiability` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [PayrollLiability.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-payroll-liabilities/src/Models/PayrollLiability.php) | `team_id`, `agency_ref`, `payee_ref`, `liability_ref`, `currency`, `amount`, `paid_amount`, `due_on`, `status`, `payment_ref`, `allocation_ref`, `exception_code`, `exception_message`, `reconciliation_ref`, `reconciled_at`, `metadata` |

### Consuming adapter specifications

- [HTTP API contract](../api/accounting-payroll-liabilities.md) · [Filament 5](../filament/accounting-payroll-liabilities.md) · [Livewire 4](../livewire/accounting-payroll-liabilities.md) · [React + Inertia](../react/accounting-payroll-liabilities.md) · [Vue + Inertia](../vue/accounting-payroll-liabilities.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/accounting-payroll-liabilities.md) · [Next.js](../nextjs/accounting-payroll-liabilities.md) · [React Native](../react-native/accounting-payroll-liabilities.md) · [Flutter & Dart](../flutter/accounting-payroll-liabilities.md)
<!-- core-implementation-plan:end -->
