# CMS: Module Cms Seo Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#module-cms-seo). Observed identity: [`liberusoftware/module-cms-seo`](../../../modules/source/liberusoftware--module-cms-seo.md). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Package contract

**Design package identifier:** `module-cms-module-cms-seo`
**Domain specification:** [Module Cms Seo](../features/module-cms-seo.md)
**Target:** Laravel 13, PHP 8.5, Composer 2, Pest 5

This package is the authoritative, provider-neutral implementation of Module Cms Seo. It owns domain behavior and data; optional API, Filament, Livewire, React, Vue, and Nuxt packages translate its public contracts for their surfaces.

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

- **Titles/descriptions**
- **Canonical URLs**
- **Robots**
- **Structured data**
- **Social cards**
- **Hreflang**
- **Index controls**
- **Content checks**
### Observed domain and transport source evidence

**Observed migration files:** [2026_08_24_140000_create_cms_seo_metadata_table.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-seo/database/migrations/2026_08_24_140000_create_cms_seo_metadata_table.php).

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [SeoMetadata.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-seo/src/Models/SeoMetadata.php) | `seoable_type`, `seoable_id`, `title`, `description`, `canonical_url`, `robots`, `structured_data`, `social_cards`, `hreflang`, `noindex`, `noarchive`, `team_id` |

### Consuming adapter specifications

- [HTTP API contract](../api/module-cms-seo.md) · [Filament 5](../filament/module-cms-seo.md) · [Livewire 4](../livewire/module-cms-seo.md) · [React + Inertia](../react/module-cms-seo.md) · [Vue + Inertia](../vue/module-cms-seo.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/module-cms-seo.md) · [Next.js](../nextjs/module-cms-seo.md) · [React Native](../react-native/module-cms-seo.md) · [Flutter & Dart](../flutter/module-cms-seo.md)
<!-- core-implementation-plan:end -->
