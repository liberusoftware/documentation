# Accounting: Credit Notes and Adjustments

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#credit-notes-and-adjustments). Observed identity: [`liberusoftware/module-accounting-credit-notes-and-adjustments`](../../../modules/source/liberusoftware--module-accounting-credit-notes-and-adjustments.md). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Canonical independent module specification

**Domain module:** `module-accounting-credit-notes-and-adjustments`
**Application:** Accounting  
**Capability group:** Sales and receivables modules  
**Source scope:** [ACCOUNTING.md](../ACCOUNTING.md)  
**Architecture:** [MODULES.md](../../../architecture/MODULES.md) · [TESTING.md](../../../standards/TESTING.md) · [API.md](../../../architecture/API.md) · [FILAMENT.md](../../../standards/FILAMENT.md) · [LIVEWIRE.md](../../../standards/LIVEWIRE.md)

## 1. Purpose

The Credit Notes and Adjustments module owns Full/partial credits, reasons, approval, invoice allocation, refund/store-credit references, tax correction, and audit. It is the authoritative boundary for this capability and must remain independently installable, testable, versioned, enabled, and reusable across compatible Liberu applications.

## 2. Full feature scope

- **Full/partial credits:** implement the complete lifecycle, validation, permissions, failure handling, audit evidence, and operator/user feedback required by this capability.
- **Reasons:** implement the complete lifecycle, validation, permissions, failure handling, audit evidence, and operator/user feedback required by this capability.
- **Approval:** implement the complete lifecycle, validation, permissions, failure handling, audit evidence, and operator/user feedback required by this capability.
- **Invoice allocation:** implement the complete lifecycle, validation, permissions, failure handling, audit evidence, and operator/user feedback required by this capability.
- **Refund/store-credit references:** implement the complete lifecycle, validation, permissions, failure handling, audit evidence, and operator/user feedback required by this capability.
- **Tax correction:** implement the complete lifecycle, validation, permissions, failure handling, audit evidence, and operator/user feedback required by this capability.
- **Audit:** implement the complete lifecycle, validation, permissions, failure handling, audit evidence, and operator/user feedback required by this capability.

## 3. Ownership and boundaries

- Own the capability's domain rules, policies, actions, queries, events, persistence, migrations, configuration, audit semantics, and failure recovery.
- Expose stable contracts, immutable DTOs/read models, commands, queries, and past-tense domain events where other modules have a legitimate integration need.
- Consume identity, organizations/teams, authorization, settings, files, notifications, queues, localization, currency, and observability from the shared foundation rather than duplicating them.
- Never depend on an application's `App\` classes, another module's private tables/models, a provider SDK in provider-neutral code, or an optional presentation framework.
- Keep Filament, Livewire, and HTTP API logic in matching one-to-one presentation packages when those surfaces are required.

## 4. Implementation strategy

### Domain model

- Define aggregates, entities, value objects, enums, invariants, lifecycle states, and transition rules using the terminology in this specification.
- Make invalid states unrepresentable where practical and enforce remaining invariants at every mutation boundary.
- Use opaque stable identifiers and explicit actor, tenant, locale, timezone, and currency context where relevant.

### Application layer

- Implement one application action per mutation/use case and purpose-built queries for reads.
- Authorize before accessing or mutating protected data; navigation or UI visibility never substitutes for a policy.
- Execute local invariant changes transactionally, dispatch events after commit, and make retryable commands idempotent.
- Model long-running or cross-module work through queued jobs, outbox/inbox delivery, sagas, compensation, and operator-visible recovery.

### Persistence and integrations

- Store only module-owned data in module-owned tables with documented indexes, constraints, retention, export, deletion, and migration behavior.
- Integrate other capabilities through contracts/events and external systems through independent provider adapters with timeouts, retries, rate limits, reconciliation, and sandbox support.
- Treat imports, webhooks, provider callbacks, files, and generated content as untrusted inputs with provenance and deduplication.

### Presentation

- Provide matching optional presentation packages only when required: `module-accounting-credit-notes-and-adjustments-filament`, `module-accounting-credit-notes-and-adjustments-livewire`, and `module-accounting-credit-notes-and-adjustments-api`.
- Each presentation package depends on this module's public boundary and presents no other independent module.
- Themes may style supported extension points but cannot replace validation, authorization, routes, or domain actions.

## 5. Security, privacy, and operations

- Apply least privilege, tenant isolation, field-level sensitivity, recent authentication/approval for risky actions, and immutable audit evidence proportionate to the capability.
- Classify personal, financial, credential, document, and regulated data; define purpose, consent, minimization, retention, export, deletion, legal hold, and residency rules.
- Redact secrets and sensitive payloads from logs, exceptions, events, metrics, snapshots, and test artifacts.
- Emit structured logs, metrics, traces, health checks, queue/provider diagnostics, and correlation identifiers with actionable runbooks and alerts.

## 6. Verification strategy

- Verify full/partial credits across allowed, denied, invalid, duplicate, concurrent, partial-failure, recovery, and tenant-isolation paths where applicable.
- Verify reasons across allowed, denied, invalid, duplicate, concurrent, partial-failure, recovery, and tenant-isolation paths where applicable.
- Verify approval across allowed, denied, invalid, duplicate, concurrent, partial-failure, recovery, and tenant-isolation paths where applicable.
- Verify invoice allocation across allowed, denied, invalid, duplicate, concurrent, partial-failure, recovery, and tenant-isolation paths where applicable.
- Verify refund/store-credit references across allowed, denied, invalid, duplicate, concurrent, partial-failure, recovery, and tenant-isolation paths where applicable.
- Verify tax correction across allowed, denied, invalid, duplicate, concurrent, partial-failure, recovery, and tenant-isolation paths where applicable.
- Verify audit across allowed, denied, invalid, duplicate, concurrent, partial-failure, recovery, and tenant-isolation paths where applicable.
- Add unit tests for pure rules/value objects and feature tests for actions, policies, validation, persistence, events, jobs, and module lifecycle.
- Add architecture tests for forbidden dependencies, `App\` coupling, provider leakage, private cross-module access, and presentation dependencies.
- Add migration/upgrade, contract, compatibility, security, performance, failure/recovery, and minimal-host installation tests as risk requires.
- Run the independent Pest 5 suite through repository-owned Composer scripts and the shared package testbench; meaningful owned PHP targets 100% line coverage without excluding difficult code.
- Run composition tests in representative host applications while keeping this repository's suite authoritative for module behavior.

## 7. Definition of done

- Every feature in scope has explicit acceptance criteria, permissions, tenant behavior, persistence ownership, events, failure handling, telemetry, and tests.
- Public contracts and presentation extension points are versioned and documented.
- Install, enable, disable, upgrade, retry/recovery, and uninstall/retention behavior is verified.
- Security, accessibility where presented, compatibility, architecture, and 100% meaningful-PHP coverage gates pass.
- README, changelog, migration guidance, runbook, CI evidence, and tagged release are available from the independent repository.

<!-- feature-technology-matrix:start -->
## Cross-technology implementation plan and feature matrix

Every aspect of this capability is implemented once in the authoritative core domain module and exposed through optional one-to-one presentation and API adapters. Clients never duplicate business invariants or write directly to another module's persistence.

### Feature and domain aspect breakdown

| Feature / aspect | Domain aggregate & invariant focus | Application action, query & audit contract |
| --- | --- | --- |
| **Full/partial credits** | Enforce lifecycle state transitions, value-object invariants, and tenant/workspace ownership for `full/partial credits`. | Expose a typed command/query DTO, recheck policy at the application boundary, and emit post-commit domain/audit events. |
| **Reasons** | Enforce lifecycle state transitions, value-object invariants, and tenant/workspace ownership for `reasons`. | Expose a typed command/query DTO, recheck policy at the application boundary, and emit post-commit domain/audit events. |
| **Approval** | Enforce lifecycle state transitions, value-object invariants, and tenant/workspace ownership for `approval`. | Expose a typed command/query DTO, recheck policy at the application boundary, and emit post-commit domain/audit events. |
| **Invoice allocation** | Enforce lifecycle state transitions, value-object invariants, and tenant/workspace ownership for `invoice allocation`. | Expose a typed command/query DTO, recheck policy at the application boundary, and emit post-commit domain/audit events. |
| **Refund/store-credit references** | Enforce lifecycle state transitions, value-object invariants, and tenant/workspace ownership for `refund/store-credit references`. | Expose a typed command/query DTO, recheck policy at the application boundary, and emit post-commit domain/audit events. |
| **Tax correction** | Enforce lifecycle state transitions, value-object invariants, and tenant/workspace ownership for `tax correction`. | Expose a typed command/query DTO, recheck policy at the application boundary, and emit post-commit domain/audit events. |
| **Audit** | Enforce lifecycle state transitions, value-object invariants, and tenant/workspace ownership for `audit`. | Expose a typed command/query DTO, recheck policy at the application boundary, and emit post-commit domain/audit events. |

### Technology delivery matrix

| Technology layer | Specification | Host & skeleton repositories | Delivery boundary |
| --- | --- | --- | --- |
| Core domain (`PHP 8.5 / Laravel 13`) | [Core plan](../core/credit-notes-and-adjustments.md) | [Source map](../SOURCE-MAPPING.md#credit-notes-and-adjustments) | Authoritative domain model, actions, queries, policies, migrations, and events |
| HTTP API (`OpenAPI 3.1 / Sanctum`) | [API plan](../api/credit-notes-and-adjustments.md) | [`project-accounting-erp-laravel-api`](https://github.com/liberusoftware/project-accounting-erp-laravel-api) | Versioned `/api/v1` REST/OpenAPI contract for independent web, mobile, and desktop clients |
| Filament 5 (`Laravel Admin`) | [Filament plan](../filament/credit-notes-and-adjustments.md) | [`project-accounting-erp-laravel-filament`](https://github.com/liberusoftware/project-accounting-erp-laravel-filament) · [`module-accounting-credit-notes-and-adjustments-filament`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-filament) (`liberusoftware/accounting-credit-notes-and-adjustments-filament`) | Resources, schemas, tables, infolists, widgets, and panel actions |
| Livewire 4 (`Server UI`) | [Livewire plan](../livewire/credit-notes-and-adjustments.md) | [`project-accounting-erp-laravel-filament`](https://github.com/liberusoftware/project-accounting-erp-laravel-filament) | Server-driven reactive components and namespaced default Blade views |
| React 19.2 + Inertia 3 | [React Inertia plan](../react/credit-notes-and-adjustments.md) | [`project-accounting-erp-laravel-inertia-react`](https://github.com/liberusoftware/project-accounting-erp-laravel-inertia-react) · [`module-accounting-credit-notes-and-adjustments-react-inertia`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-react-inertia) (`@liberusoftware/module-accounting-credit-notes-and-adjustments-react-inertia`) | Laravel session/CSRF routes with typed Inertia page props and shared React primitives |
| Vue 3 + Inertia 3 | [Vue Inertia plan](../vue/credit-notes-and-adjustments.md) | [`project-accounting-erp-laravel-inertia-vue`](https://github.com/liberusoftware/project-accounting-erp-laravel-inertia-vue) · [`module-accounting-credit-notes-and-adjustments-vue-inertia`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-vue-inertia) (`@liberusoftware/module-accounting-credit-notes-and-adjustments-vue-inertia`) | Laravel session/CSRF routes with Vue SFC pages and shared composables |
| Laravel Rust (`Full-Stack + Inertia`) | [Laravel Rust wayfinder](../../wayfinders/laravel-rust.md) · [Core](../core/credit-notes-and-adjustments.md) · [React](../react/credit-notes-and-adjustments.md) / [Vue](../vue/credit-notes-and-adjustments.md) | `project-accounting-erp-laravel-rust` · `module-accounting-credit-notes-and-adjustments-laravel-rust` (`liberu-accounting-credit-notes-and-adjustments`) | Full-stack Rust (Axum/Tokio/SQLx) backend + optional `/api/v1` parity reusing Inertia 3 React/Vue UI |
| Laravel Go (`Full-Stack + Inertia`) | [Laravel Go wayfinder](../../wayfinders/laravel-go.md) · [Core](../core/credit-notes-and-adjustments.md) · [React](../react/credit-notes-and-adjustments.md) / [Vue](../vue/credit-notes-and-adjustments.md) | `project-accounting-erp-laravel-go` · `module-accounting-credit-notes-and-adjustments-laravel-go` (`github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-laravel-go`) | Full-stack Go (`net/http`/Chi/pgx) backend + optional `/api/v1` parity reusing Inertia 3 React/Vue UI |
| Nuxt 4 + Vue 3 | [Nuxt plan](../nuxt/credit-notes-and-adjustments.md) | [`project-accounting-erp-nuxt-vue`](https://github.com/liberusoftware/project-accounting-erp-nuxt-vue) · [`module-accounting-credit-notes-and-adjustments-nuxt`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-nuxt) (`@liberusoftware/module-accounting-credit-notes-and-adjustments-nuxt`) | Standalone Vue SSR client consuming `project-accounting-erp-laravel-api` with isolated caches |
| Next.js + React 19.2 | [Next.js plan](../nextjs/credit-notes-and-adjustments.md) | [`project-accounting-erp-next-react`](https://github.com/liberusoftware/project-accounting-erp-next-react) · [`module-accounting-credit-notes-and-adjustments-nextjs`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-nextjs) (`@liberusoftware/module-accounting-credit-notes-and-adjustments-nextjs`) | App Router Server/Client components consuming `project-accounting-erp-laravel-api` |
| React Native + Expo | [React Native plan](../react-native/credit-notes-and-adjustments.md) | [`project-accounting-erp-mobile-react`](https://github.com/liberusoftware/project-accounting-erp-mobile-react) · [`module-accounting-credit-notes-and-adjustments-react-native`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-react-native) (`@liberusoftware/module-accounting-credit-notes-and-adjustments-react-native`) | Native iOS/Android mobile screens with SecureStore credentials and offline recovery |
| Flutter mobile | [Flutter plan](../flutter/credit-notes-and-adjustments.md) | [`project-accounting-erp-mobile-flutter`](https://github.com/liberusoftware/project-accounting-erp-mobile-flutter) · [`module-accounting-credit-notes-and-adjustments-flutter`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-flutter) (`module_accounting_credit_notes_and_adjustments_flutter`) | Native iOS/Android Dart/Flutter widgets and typed repository client |
| Dart mobile & desktop | [Flutter & Dart plan](../flutter/credit-notes-and-adjustments.md) | [`project-accounting-erp-dart-mobile`](https://github.com/liberusoftware/project-accounting-erp-dart-mobile) · [`module-accounting-credit-notes-and-adjustments-dart-mobile`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-dart-mobile) (`module_accounting_credit_notes_and_adjustments_dart_mobile`)<br>[`project-accounting-erp-dart-desktop`](https://github.com/liberusoftware/project-accounting-erp-dart-desktop) · [`module-accounting-credit-notes-and-adjustments-dart-desktop`](https://github.com/liberusoftware/module-accounting-credit-notes-and-adjustments-dart-desktop) (`module_accounting_credit_notes_and_adjustments_dart_desktop`) | Dedicated mobile (`iOS`/`Android`) and desktop (`Linux`/`macOS`/`Windows`) Flutter hosts |
<!-- feature-technology-matrix:end -->
