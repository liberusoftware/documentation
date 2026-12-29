# Liberu Composable Package and Module Architecture

## Canonical Implementation Specification

**Status:** Source of truth
**Applies to:** All Liberu repositories, Composer packages, applications, and distributions
**Target stack:** Laravel 13, PHP 8.5, Filament 5, Livewire 4 — plus compiled **Go** ([Laravel Go](../standards/LARAVEL-GO.md)) and **Rust** ([Laravel Rust](../standards/LARAVEL-RUST.md)) full-stack backend/API alternatives reusing Liberu's Inertia 3 React/Vue frontend modules
**Related specifications:** [projects/boilerplate/BOILERPLATE.md](../projects/boilerplate/BOILERPLATE.md) · [THEMES.md](../standards/THEMES.md) · [API.md](API.md) · [DOCUMENTATION.md](../standards/DOCUMENTATION.md) · [TESTING.md](../standards/TESTING.md) · [LARAVEL-GO.md](../standards/LARAVEL-GO.md) · [LARAVEL-RUST.md](../standards/LARAVEL-RUST.md)

## 1. Purpose

Liberu is a composable Laravel ecosystem built from independently reusable Composer packages. Modules use one unified design approach and may be mixed into different repository-based projects whenever their capabilities are required. Applications remain independent, while their modules are designed—within declared dependencies and compatibility constraints—to work in any Liberu repository and, where practical, any compatible Laravel application.

Each module is developed and released from an independent GitHub repository under the [`liberusoftware`](https://github.com/liberusoftware) organization. Composer resolves module versions, while the custom Liberu Composer installer places module packages in the host application's `/modules` directory instead of `/vendor`.

This document defines how Liberu capabilities are decomposed, packaged, named, discovered, installed, integrated, presented, tested, versioned, and operated. Product scopes define _what_ to build. This document defines _where behavior belongs and how its boundaries interact_.

Adoption is progressive: personal users and SMEs may run a smaller topology, but they use the same core packages, authorization, data ownership, migrations, contracts, and recovery rules as enterprise installations. See [ADOPTION.md](ADOPTION.md) for profile-specific infrastructure and evidence.

The governing principle is:

> Build a capability once, package it independently, and compose it into every application that needs it.

## 2. Architectural vocabulary

| Term                 | Meaning                                                                                                                |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Repository           | Independent development, governance, and release workspace for an application, module, theme, or distribution          |
| Composer package     | Smallest independently versioned, installable, dependency-declaring code unit                                          |
| Capability           | Cohesive business or platform responsibility exposed through a stable public boundary                                  |
| Module               | An installed package capability represented in the runtime registry and subject to enablement/lifecycle rules          |
| Product              | A domain ecosystem such as CMS, Billing, or Ecommerce, normally composed from several packages                         |
| Application          | Deployable host (Laravel PHP, **Laravel Go**, or **Laravel Rust**) that selects packages/modules/crates, panels, routes, infrastructure, configuration, and enabled capabilities |
| Go / Rust backend module | Independently versioned Go module (`module-{capability}-laravel-go`) or Cargo crate (`module-{capability}-laravel-rust` / `liberu-{capability}`) that replaces Laravel PHP for the backend/API layer while reusing Inertia 3 React/Vue frontend modules |
| Distribution package | Implementation-free Composer metapackage that installs a supported package set for convenience                         |
| Provider adapter     | Package implementing a provider-neutral contract for one external system or regional implementation                    |
| Presentation package | Optional Filament, Livewire, API, or other interface adapter built on domain packages                                  |
| Theme                | Presentation assets and rendering overrides governed by `THEMES.md`; never a domain capability                         |

These terms are not interchangeable. In particular, installing code with Composer does not automatically enable or entitle its runtime capability.

For the standard module model, one independent GitHub repository contains one primary module Composer package. Aggregate/distribution and contract-only repositories are permitted where their category requires a different shape.

## 3. Architectural hierarchy

Dependencies point downward toward more stable and reusable abstractions:

```text
Application / Distribution
           |
Product and Presentation Packages
           |
Reusable Capability Core + Provider Adapters
           |
Domain Contracts and Shared Value Types
           |
Boilerplate Foundation
```

The four functional levels are:

1. **Foundation:** generic application infrastructure defined by `projects/boilerplate/BOILERPLATE.md`.
2. **Reusable capabilities:** provider-neutral business capabilities usable by several products.
3. **Product capabilities:** behavior genuinely specific to one product domain.
4. **Applications and distributions:** deployable compositions and convenience dependency sets.

An application consumes the lowest-level package that provides what it needs. It must not install an entire product repository to obtain one capability.

## 4. Mandatory architecture rules

1. A repository is not automatically a package.
2. A product is not automatically a capability or module.
3. One package has one cohesive primary responsibility and one authoritative owner.
4. Reusable behavior is extracted only when it has a stable boundary and genuine reuse; speculative abstractions are avoided.
5. Applications compose packages; packages never depend on an application's `App\\` classes.
6. Dependencies point toward reusable contracts and foundation, never toward a consuming product.
7. Provider-neutral core packages never depend on provider adapters or vendor SDKs.
8. Provider-specific data and SDK usage remain inside the corresponding adapter package.
9. Domain packages never depend on Filament, themes, or another optional presentation layer.
10. Modules communicate through public contracts, commands, queries, events, registries, or stable identifiers—not another package's internal classes or tables.
11. Required dependencies are explicit, directional, version-constrained, and cycle-free.
12. Installation, runtime enablement, authorization, and commercial entitlement are distinct concerns.
13. Disabling or uninstalling a module never silently deletes data.
14. Side effects are authorized, auditable, idempotent, observable, and recoverable.
15. Shared foundation behavior is consumed from `projects/boilerplate/BOILERPLATE.md`, not reimplemented by products.
16. Modules follow the same manifest, lifecycle, extension, testing, and documentation approach across all repositories.
17. A module must not assume which Liberu product application hosts it; product-specific optimization is declared without creating an unnecessary hard dependency.
18. Every module has an independent `liberusoftware` GitHub repository and a complete README unless an approved ADR documents an exception.
19. Every module test suite runs from its own repository through the canonical shared package testbench; tests must not depend on a host application's `Tests\\TestCase`.
20. Test bootstrap is shared once, while each repository owns its Composer command aliases and CI workflows; a second scripts/tooling package must not duplicate or proxy those responsibilities.

## 5. Package categories

Every package declares exactly one primary category.

### 5.1 Foundation packages

Foundation packages implement cross-repository application infrastructure: module management, identity, organizations, authorization, audit, settings, localization, currency context, notifications, files, queues, and observability. Their canonical feature boundaries are defined only in `projects/boilerplate/BOILERPLATE.md`.

Foundation must not become a miscellaneous shared-code layer. A class belongs here only when it is domain-neutral and broadly reusable.

### 5.2 Contract packages

Contract packages define stable boundaries for capabilities with several consumers or implementations. They contain interfaces, immutable DTOs/value objects, enums, capability descriptors, and shared exceptions. They do not contain provider SDKs, Eloquent models, migrations, UI, or orchestration.

Examples: `liberusoftware/payment-contracts`, `liberusoftware/tax-contracts`, `liberusoftware/search-contracts`, and `liberusoftware/ai-contracts`.

Use a separate contract package only when consumers need the abstraction without the core implementation. Otherwise, keep the public contracts in the capability package to avoid package fragmentation.

### 5.3 Capability core packages

Capability packages own provider-neutral business behavior, orchestration, persistence, policies, and events reusable across products. Examples include `liberusoftware/payment-core`, `liberusoftware/subscription-core`, `liberusoftware/media-core`, and `liberusoftware/customer-core`.

A core package depends on contracts but not on an external provider implementation. It discovers optional implementations through explicit registration.

### 5.4 Provider and regional adapter packages

An adapter connects one contract to one external provider, protocol, jurisdiction, or platform. Examples include `liberusoftware/payment-stripe`, `liberusoftware/storage-s3`, `liberusoftware/ai-openai`, and `liberusoftware/tax-uk`.

Each adapter owns its SDK, credentials/configuration, provider identifiers, webhook receipts, mappings, rate-limit behavior, retries, sandbox support, and reconciliation logic. A provider adapter can be installed without changing the consuming domain.

### 5.5 Product packages

Product packages contain behavior specific to a product ecosystem, such as `liberusoftware/cms-publishing`, `liberusoftware/ecommerce-cart`, `liberusoftware/crm-opportunities`, or `liberusoftware/billing-invoices`. They may consume foundation and reusable capabilities but cannot duplicate them.

### 5.6 Presentation packages

Presentation is an optional adapter over domain packages. GitHub repositories use the `module-` slug prefix (`module-cms-content-filament`, `module-cms-pages-filament`, `module-cms-content-api`, `module-cms-content-livewire`, `module-cms-content-react-native`, `module-cms-content-flutter`), while new Composer packages omit `module-` (`liberusoftware/cms-content-filament`, `liberusoftware/cms-content-api`, `liberusoftware/cms-content-livewire`); existing published manifests retain their published identities (see §9).

- A Filament package may provide plugins, resources, pages, widgets, forms, tables, actions, and navigation.
- Every independent domain module requiring admin, application, staff, operations, tenant, or other Filament panel access has one matching Filament presentation package (GitHub repo `module-{independent-module-name}-filament`, new Composer identity `liberusoftware/{independent-module-name}-filament`). That package presents only its matching domain module, covers all panels that module requires, and follows `FILAMENT.md`; umbrella product Filament packages must not combine several independent modules.
- Every independent domain module requiring Livewire UI has one matching Livewire presentation package (GitHub repo `module-{independent-module-name}-livewire`, new Composer identity `liberusoftware/{independent-module-name}-livewire`) following `LIVEWIRE.md`; umbrella product Livewire packages must not absorb unrelated independent modules.
- A React Native or Flutter presentation package may provide mobile screens, device integrations, offline UX, and platform release configuration.
- Every independent domain module requiring HTTP API access has one matching API presentation package (GitHub repo `module-{independent-module-name}-api`, new Composer identity `liberusoftware/{independent-module-name}-api`). It presents only that domain module, covers all required API audiences, and follows `API.md`; application façades compose APIs without absorbing their ownership.
- Presentation packages depend on the domain contracts/actions they expose; domain packages never depend on them.
- Blade/CSS/JavaScript/assets and theme overrides also comply with `THEMES.md`.

### 5.7 Aggregate distribution packages

An aggregate such as `liberusoftware/ecommerce` may require a supported set of packages for convenient installation. It contains no domain implementation, migrations, or provider assumptions. Users remain free to install only `liberusoftware/ecommerce-catalog` or another subset.

## 6. Repository design

Applications and modules are independent repositories. An application repository composes released module packages; a module repository owns one cohesive capability and can be installed into multiple applications.

Application repository:

```text
project-cms-laravel-filament/
├── modules/             # Composer-installed Liberu modules; tracked in Git
│   ├── cms-core/
│   ├── cms-content/
│   ├── cms-content-filament/   # (or legacy manifest basename for existing packages)
│   ├── cms-pages/
│   └── cms-pages-filament/
├── app/                 # application-specific composition only
├── bootstrap/
├── config/
├── routes/
├── tests/               # cross-package/application tests
├── composer.json        # module requirements + Liberu installer plugin
└── composer.lock
```

Module source repository:

```text
github.com/liberusoftware/module-cms-content/
├── composer.json        # name: "liberusoftware/cms-content" (new packages omit module-)
├── module.json
├── README.md
├── CHANGELOG.md
├── src/
├── database/
├── resources/
└── tests/
```

The root application owns Laravel bootstrapping, environment/deployment configuration, package selection, panel composition, application routes, and cross-module integration tests. Reusable domain behavior does not remain under root `app/`.

The independent module repository owns implementation, releases, issues, tests, coverage, documentation, and its compatibility matrix. Product repositories consume tagged versions and contribute generic fixes back to the module repository rather than maintaining divergent copies.

## 6.1 Composer installation policy

The canonical custom installer package is `liberusoftware/composer-installer`. It is a Composer plugin trusted through Composer's `allow-plugins` configuration and handles at least these package types:

| Composer package type | Install location                       |
| --------------------- | -------------------------------------- |
| `liberu-module`       | `<project-root>/modules/{module-name}` |
| `liberu-theme`        | `<project-root>/themes/{theme-name}`   |

Module `composer.json` files declare `"type": "liberu-module"` and a stable installer name in Composer `extra` metadata. The plugin must validate names, reject absolute paths and traversal, detect collisions, install deterministically, support install/update/remove, and remain compatible with Composer 2 security and plugin APIs.

Only Liberu module/theme package code uses the custom locations. Composer itself, Laravel/framework packages, vendor SDKs, and ordinary third-party libraries remain under `/vendor`. Modules continue to use Composer-generated autoloading; applications must not create a competing manual class scanner.

An application must explicitly require both the selected modules and the installer plugin. `composer.lock` remains authoritative for resolved versions. Production builds use non-interactive, locked, reproducible Composer installation and fail if the installer plugin or declared path policy is unavailable.

The application root is the single owner of `liberusoftware/composer-installer` and its `allow-plugins` entry. Individual modules declare their package type and installer name but do not repeat the installer plugin as a runtime requirement. This avoids several packages imposing or duplicating a root-only Composer plugin decision.

## 6.2 Tracked `/modules` policy

The current decision is **not to add `/modules` to `.gitignore`**. Installed module contents are committed in each consuming application repository alongside `composer.json` and `composer.lock`.

This policy provides visible and reviewable module changes, deterministic deployment inputs, and an application-level record of the exact composed code. It also requires discipline:

- run Composer commands to add/update/remove modules; never edit installed module files directly in a consuming application;
- make source changes in the module's independent repository, release a version, then update the consuming application;
- commit `composer.json`, `composer.lock`, and the corresponding `/modules` changes together;
- review installed-code diffs and release notes during dependency updates;
- CI performs a clean locked install and fails if it produces an uncommitted `/modules` diff;
- security/dependency tooling scans both `/vendor` and `/modules` as appropriate;
- merge conflicts in generated installed content are resolved by Composer from the intended lockfile, not by hand-merging module code.

This is a fleet-wide host requirement, including after promotion. Keep `/modules` and `/themes` committed; a downstream ignore-policy ADR does not override it. The independent module repository remains the source of truth.

## 7. Standard package layout

```text
payment-core/             # root of its independent GitHub repository
├── .github/
│   └── workflows/
│       ├── compatibility.yml
│       ├── install.yml
│       └── tests.yml
├── composer.json
├── module.json
├── README.md
├── CHANGELOG.md
├── config/payment.php
├── database/
│   ├── factories/
│   ├── migrations/
│   └── seeders/
├── resources/
│   ├── lang/
│   └── views/           # functional defaults only, if needed
├── routes/              # only routes owned by this package
├── src/
│   ├── Actions/
│   ├── Contracts/
│   ├── Data/
│   ├── Domain/
│   ├── Events/
│   ├── Exceptions/
│   ├── Jobs/
│   ├── Listeners/
│   ├── Models/
│   ├── Policies/
│   ├── Providers/
│   ├── Queries/
│   ├── Services/
│   └── PaymentServiceProvider.php
└── tests/
    ├── Architecture/
    ├── Feature/
    └── Unit/
```

Create only directories the package uses. `src/` is its PSR-4 root. Filament classes belong in a separate presentation package rather than a `src/Filament` directory in the domain package. Composer installs this repository under `/modules/payment-core` in a consuming project.

## 8. Package independence

Every package that represents an architectural boundary must, where technically meaningful:

- have its own Composer metadata, namespace, service provider, manifest, configuration, migrations, tests, changelog, and documentation;
- declare PHP, Laravel, Liberu, framework, and extension dependencies explicitly;
- avoid unrelated product dependencies and application-specific helpers/configuration;
- boot in a clean supported Laravel host with only declared requirements installed;
- expose safe extension points instead of requiring source publication or copying;
- be independently testable and versionable even when released with a coordinated repository version.
- publish tagged releases from its independent `liberusoftware` repository and declare which applications/framework versions are tested.
- provide an independently runnable Pest 5 suite using the shared Liberu package testbench rather than a consuming application's test case.

Do not create a package for every class or table. Split when responsibility, dependency direction, optional installation, release cadence, provider isolation, ownership, or reuse requires a boundary.

## 9. Naming conventions

A repository slug, design identifier, Composer identity, module manifest name and PHP namespace are separate identifiers. Install using `composer.json` `name`, and autoload using its declared PSR-4 mapping. Older design pages often use `module-{...}` without a vendor: that is a design identifier, not a valid complete Composer identity.

For new packages, use a clear vendor/product/capability/role identity. Existing source packages use both prefixed and unprefixed names; preserve their published identity and compatibility rather than renaming consumers to match a documentation example.

| Package role | New-package naming pattern | Example design identity |
| --- | --- | --- |
| Product capability | `liberusoftware/{product}-{capability}` | `liberusoftware/ecommerce-cart` |
| Shared contract | `liberusoftware/{capability}-contracts` | `liberusoftware/payment-contracts` |
| Shared core | `liberusoftware/{capability}-core` | `liberusoftware/payment-core` |
| Provider adapter | `liberusoftware/{capability}-{provider}` | `liberusoftware/payment-stripe` |
| PHP API adapter | `liberusoftware/{product-or-capability}-api` | `liberusoftware/ecommerce-cart-api` |
| Filament adapter | `liberusoftware/{product-or-capability}-filament` | `liberusoftware/ecommerce-cart-filament` |
| Livewire adapter | `liberusoftware/{product-or-capability}-livewire` | `liberusoftware/ecommerce-cart-livewire` |
| Aggregate distribution | `liberusoftware/{product}` | `liberusoftware/ecommerce` |

The examples above specify naming patterns, not registry availability. The source inventory observes `liberusoftware/activity-comments`, `liberusoftware/module-crm-core`, and `liberusoftware/module-cms-publishing`, among other conventions. Those exact manifest names remain authoritative for their existing consumers. A repository can retain a `module-` prefix while its Composer name omits it. Compatibility symlinks in application trees are directory aliases, not additional packages.

JavaScript adapters need their own `package.json` when independently published to npm. Proposed names such as `@liberusoftware/{capability}-nextjs` require scope ownership and registry checks before publication; PHP package identities and repository slugs do not establish an npm identity. A private application root is not an npm library. Flutter packages follow Dart package metadata and their intended registry/distribution workflow rather than being published to npm by analogy.

Namespaces may contain product, capability and adapter segments where the actual PSR-4 mapping declares them. Never derive an import mechanically from a repository slug when the manifest is available. See the [observed package references](../modules/source/README.md), [design-to-source mapping](source-design-mapping.json), and [Ecommerce naming/source guide](../projects/ecommerce/SOURCE-APPLICATION.md).

Additional conventions:

| Item             | Convention                         | Example                   |
| ---------------- | ---------------------------------- | ------------------------- |
| Namespace        | `Liberu\\{Domain}\\{Capability}`   | `Liberu\\Payment\\Core`   |
| Manifest name    | Stable Composer-aligned kebab-case | `payment-core`            |
| Database tables  | Package-owned prefix where useful  | `payment_transactions`    |
| Routes           | Package-prefixed names             | `billing.invoices.show`   |
| Permissions      | `{module}.{resource}.{action}`     | `billing.invoices.refund` |
| Events           | Past-tense domain fact             | `PaymentCaptured`         |
| Commands/actions | Imperative intent                  | `CapturePayment`          |

Released names are public contracts. Renaming requires compatibility aliases or a documented migration.

## 10. Composer and manifest contracts

Composer is authoritative for code installation and static dependency resolution. Module packages declare `"type": "liberu-module"`, expose a stable installer name, and contain `module.json`. The application root requires the compatible installer plugin as defined in section 6.1:

```json
{
  "$schema": "https://schemas.liberu.dev/module/v1.json",
  "name": "payment-core",
  "display_name": "Payments",
  "description": "Provider-neutral payment orchestration.",
  "version": "1.0.0",
  "category": "capability",
  "provider": "Liberu\\Payment\\Core\\PaymentServiceProvider",
  "requires": {
    "php": "^8.5",
    "laravel": "^13.0",
    "packages": { "liberusoftware/payment-contracts": "^1.0" }
  },
  "suggests": { "liberusoftware/payment-stripe": "^1.0" },
  "capabilities": ["payments.orchestrate"],
  "default_enabled": false
}
```

The manifest describes runtime capability, lifecycle, compatibility, and optional relationships; it does not replace Composer. Contract-only packages and metapackages need no runtime provider or enablement entry unless they expose runtime capability.

CI validates the versioned schema, Composer/manifest consistency, dependency ranges, unique names/capabilities, category rules, cycles, providers, and referenced resources. Deployment configuration—not the package manifest—decides enablement.

The manifest also declares tested host families and any intentional product optimization. Compatibility is capability-based: a module may be installed in another repository when required contracts and versions are present. Missing optional capabilities disable the related integration gracefully; missing required capabilities fail dependency validation with an actionable message.

### 10.1 Canonical Composer test setup

Module repositories target the stable Pest 5 line and declare testing dependencies only under `require-dev`. The canonical baseline is:

```json
{
  "require-dev": {
    "liberusoftware/package-testbench": "^1.0",
    "pestphp/pest": "^5.0",
    "pestphp/pest-plugin-laravel": "^5.0"
  },
  "autoload-dev": {
    "psr-4": {
      "Liberu\\PaymentCore\\Tests\\": "tests/"
    }
  },
  "scripts": {
    "test": "pest --ci",
    "test:unit": "pest tests/Unit",
    "test:feature": "pest tests/Feature",
    "test:coverage": "pest --ci --coverage --min=100 --coverage-clover=build/coverage/clover.xml --coverage-html=build/coverage/html",
    "test:parallel": "pest --parallel"
  }
}
```

Use the package's real namespace and only include scripts for suites it provides. Pest 5 and Pest-maintained plugins use compatible `^5.0` constraints and run on the PHP 8.5 target. Do not require `phpunit/phpunit` separately when Pest supplies the compatible PHPUnit runtime. Optional Pest plugins are added only when their evidence is used.

`liberusoftware/package-testbench` is the one reusable test bootstrap for module and theme packages. It owns the common Orchestra Testbench application, shared package-loading helpers, deterministic fakes, and reusable boundary assertions. It must not own module-specific behavior tests. Repositories do not create or require a parallel scripts package: their short Composer aliases remain local and invoke the installed Pest binary directly.

## 11. Installation, enablement, and entitlement

```text
Installed  -> code is present through Composer
Enabled    -> capability is active in this application/deployment
Entitled   -> actor, tenant, site, or plan may use the enabled capability
Authorized -> current actor may perform this operation on this record
```

These gates are evaluated independently. An installed Stripe adapter may be enabled for one site, commercially entitled for one plan, and still unavailable to an actor lacking refund permission.

Feature flags control rollout behavior inside an enabled capability. They do not substitute for Composer dependencies, installation migrations, entitlement, or authorization.

## 12. Discovery and lifecycle

The module manager performs deterministic startup:

1. Read manifests from Composer package metadata and configured local paths.
2. Validate manifest, Composer, application, and framework compatibility.
3. Resolve required dependencies, capabilities, and cycles.
4. Read installed version and deployment enablement state.
5. Sort enabled modules topologically with a stable tie-breaker.
6. Register service providers and cache the resolved registry in production.
7. Boot routes, policies, commands, events, schedules, views, and presentation plugins.

Application discovery configuration is derived from validated installed manifests rather than maintained literal package lists. `config/modules.php` may retain an environment override, but its default set comes from manifest `default_enabled` values. A production capability intended to boot by default declares that intent in its own manifest; demo/reference modules are never enabled or required in production unless explicitly selected.

The lifecycle is:

| Action    | Required behavior                                                                     |
| --------- | ------------------------------------------------------------------------------------- |
| Install   | Validate dependencies, run idempotent migrations/hooks, and record version            |
| Enable    | Confirm installation/dependencies and expose capability entry points                  |
| Disable   | Stop new entry points and schedules while retaining data and safe background handling |
| Upgrade   | Run ordered migrations/hooks with compatibility and recovery guidance                 |
| Uninstall | Require explicit retention/export choice; preserve data by default                    |

Production lifecycle changes use deployments or privileged audited jobs, locks, progress reporting, and interruption recovery. Schema changes never run inside an ordinary web request.

## 13. Dependency inversion and provider adapters

The required direction is:

```text
Consuming product -> capability contract <- capability core
                                         <- provider adapter -> vendor SDK/API
```

For payments:

```text
ecommerce-checkout -> payment-contracts <- payment-core
                                        <- payment-stripe -> Stripe SDK
                                        <- payment-paypal -> PayPal SDK
```

Ecommerce and Billing depend on provider-neutral payment contracts/core. They never call a Stripe class, persist a Stripe intent identifier, or switch on provider names. `payment-stripe` alone uses the Stripe SDK and owns Stripe identifiers/webhook mappings.

This is dependency inversion: high-level domain policy and low-level adapters both depend on stable abstractions. Laravel container bindings or explicit registries connect them at application composition time.

## 14. Registries, strategies, and factories

Use an explicit capability registry when multiple implementations may coexist or be selected per tenant/site/context:

```text
PaymentGateway contract
        |
PaymentGatewayRegistry
        |-- StripePaymentGateway
        |-- PayPalPaymentGateway
        `-- AdyenPaymentGateway
```

- **Registry:** discovers named implementations and their declared capabilities.
- **Strategy:** selects behavior through a common contract without provider conditionals in consumers.
- **Factory/resolver:** creates a correctly configured implementation for trusted context.
- **Adapter:** translates provider concepts into domain contracts and back.

Registrations are explicit, collision-checked, cacheable, and inspectable. Resolution failures are actionable. Do not use a service locator throughout domain code; inject the narrow contract or an orchestration service.

## 15. Other required design patterns

- **Ports and adapters:** domain actions/contracts are ports; HTTP, Filament, queues, persistence, and providers are adapters.
- **Application service/action:** one use case coordinates authorization, domain objects, persistence, and events without embedding logic in controllers/components.
- **Command/query separation:** mutations express intent; authorized queries return purpose-built read models without exposing internal repositories.
- **Domain events:** immutable, past-tense facts decouple downstream work and projections.
- **Outbox/inbox:** transactionally publish events and deduplicate asynchronous consumption.
- **State machine:** model valid lifecycle transitions, guards, side effects, and terminal states explicitly.
- **Saga/process manager:** coordinate long-running cross-package workflows with recorded state and compensation.
- **Anti-corruption layer:** translate external or legacy terminology at the adapter boundary rather than leaking it into the domain.
- **Specification/policy:** encapsulate reusable eligibility and authorization rules with testable inputs.
- **Decorator/middleware:** add telemetry, caching, retries, or policy around contracts without changing domain implementations.

Patterns solve demonstrated design forces; they are not mandatory ceremony. Public abstractions must earn their maintenance cost through clarity, substitution, testing, or reuse.

## 16. Public package boundaries

A package may expose only documented surfaces:

- contracts and immutable DTOs/value objects;
- actions/commands for requested state changes;
- authorized queries or read models;
- versioned domain events describing completed facts;
- registries and capability descriptors;
- documented routes, APIs, commands, permissions, and extension points.

Models, migrations, tables, repositories, internal services, framework listeners, and provider payloads are private unless explicitly documented. Consumers must not instantiate another package's concrete internals merely because Composer autoloading makes them visible.

## 17. Data and database ownership

Each package owns its schema and authoritative writes. For example:

```text
payment-core       -> payments, payment_transactions
payment-stripe     -> stripe_payment_intents, stripe_webhook_receipts
ecommerce-orders   -> orders, order_items
billing-invoices   -> invoices, invoice_items
```

- Provider identifiers live in provider adapter tables, never consuming product tables.
- Cross-package references use stable platform identifiers, normally ULIDs, plus documented contracts.
- Direct cross-package foreign keys are used only for an explicit required dependency and cannot force an optional package to exist.
- A package never queries or mutates another package's tables directly.
- Shared concepts such as identity have one explicit owner; product packages add domain profiles keyed to that owner.
- Cross-product reporting consumes governed events/read models rather than coupling transactional schemas.
- Expand schema before new code depends on it and contract only after old consumers retire.
- Uninstall does not drop production data automatically.

## 18. Events, queues, and workflows

- Events carry stable identifiers and necessary facts, not serialized Eloquent models or provider payloads.
- Schemas are versioned; breaking changes publish a new version with a transition plan.
- Consumers are idempotent and account for duplicates and relevant out-of-order delivery.
- External calls, bulk work, file processing, and slow projections use queued jobs.
- Jobs declare actor/tenant context, timeout, retry, backoff, uniqueness, cancellation, and failure behavior.
- Publish transactional events through an outbox or after-commit mechanism; consumers persist inbox/deduplication state where needed.
- Long-running cross-package workflows record state and provide compensation or operator recovery.

Synchronous calls are appropriate for validation or queries that must complete inside one request and have a required dependency. Events are appropriate for facts and optional/asynchronous reactions. Do not use events to hide a required response or transactional invariant.

## 19. Service providers and application composition

`register()` binds contracts and merges configuration without request state or side effects. `boot()` registers package-owned routes, policies, commands, events, schedules, views, and publishable resources. Providers are idempotent and safe during configuration/route caching, CLI, queue, scheduler, test, and HTTP runtimes.

The application composition root selects:

- installed packages and provider adapters;
- enabled runtime modules and site/tenant configuration;
- concrete contract bindings and registry selections;
- Filament panels and presentation plugins;
- queue, cache, storage, database, broadcast, and observability infrastructure;
- deployment-specific security and entitlement policy.

Packages supply safe defaults and extension points. They do not inspect the host application's concrete classes or silently override unrelated bindings.

## 20. Filament, Livewire, API, and themes

Filament is an integration layer, not a domain dependency:

```text
Application panel
    |-- CMS Content Filament plugin -> CMS Content domain package
    `-- CMS Pages Filament plugin -> CMS Pages domain package

CMS domain packages -X-> Filament
```

The root application defines panels. Presentation packages contribute explicit plugins. Domain packages remain usable through APIs, console commands, jobs, custom Livewire applications, or third-party Laravel applications without Filament installed.

- Controllers, Livewire components, and Filament actions invoke authorized application actions; they do not own domain rules.
- APIs use versioned resources, consistent errors, pagination, rate limits, and idempotency keys for retried writes.
- Filament resources apply policies and tenant scope to pages, actions, relation managers, exports, and global search.
- Themes may override stable views and assets but cannot replace routes, validation, policies, or business actions.
- CSS, JavaScript, Blade, layout, media, and Livewire presentation requirements follow `THEMES.md`.

## 21. External integrations and webhooks

Each provider adapter documents authentication, capabilities, provider mapping, webhook verification, rate limits, timeouts, retries, idempotency, sandbox behavior, observability, data residency, and reconciliation.

Webhook ingestion verifies authenticity, persists a receipt before processing, deduplicates provider event IDs, returns promptly, and processes asynchronously. Synchronizations use cursors/checkpoints with operator-visible replay and reconciliation. Provider outages degrade only dependent capabilities where possible.

## 22. Identity, tenancy, authorization, and configuration

Foundation behavior is consumed from `projects/boilerplate/BOILERPLATE.md`. Domain packages:

- reference stable identity/organization/team identifiers and own only domain-specific profiles;
- accept trusted tenant/actor context through contracts rather than resolving it independently;
- declare permissions following `{module}.{resource}.{action}` and enforce policies at every entry point;
- keep configuration typed, validated, cache-compatible, and free of committed secrets;
- treat feature flags as temporary rollout controls with owner, telemetry, and removal date;
- require recent authentication, approval, or separation of duties where domain risk warrants it.

Team-agnostic privileged-role lookup belongs to the `roles-permissions` capability as a small service exposed through the existing `PrivilegedActor` seam. Its public operation answers whether an actor holds any requested role in any team without leaking the roles package's storage model. When Filament, Telescope, or Pulse require framework-defined host method names, the application retains the three expected methods only as one-line delegations to that service; it must not duplicate lookup rules in the host.

## 23. Observability and operations

Every runtime package supplies structured logs with correlation/module/tenant/actor identifiers, critical workflow metrics, required-versus-optional health checks, failed-job visibility, safe replay, and redaction rules. Operational packages include runbooks for expected failures, migrations, rollback, reconciliation, and provider outage.

Applications establish SLOs and alerts for end-to-end workflows; package telemetry provides the attributable signals without requiring knowledge of a specific monitoring vendor.

## 24. Testing strategy

Every package follows [TESTING.md](../standards/TESTING.md#13-coverage-policy), uses stable Pest 5 as the primary runner, and requires:

- unit tests for domain rules and value objects;
- feature tests for actions, policies, validation, persistence, and tenant isolation;
- contract tests shared by every implementation of a public contract;
- event/API schema compatibility tests;
- migration and upgrade tests from supported released versions;
- architecture tests preventing forbidden dependency directions, `App\\` coupling, domain-to-Filament dependencies, provider SDK leakage, and cross-package table access;
- failure tests for retries, duplicates, concurrency, partial workflows, authorization denial, and provider errors;
- an independent-install test in a minimal Laravel application.

Every published package's tests execute from that package repository with `composer install` followed by its own `composer test`; they must not import or extend the host application's `Tests\\TestCase`. Test classes use an autoloadable, correctly cased PSR-4 namespace declared in `autoload-dev`. The canonical `liberusoftware/package-testbench` supplies shared Laravel bootstrapping so behavior tests can remain with their owner without becoming host-coupled.

Architecture tests inspect every owned production PHP file and catch `App\\` dependencies expressed through imports, inheritance, implementation, instantiation, static references, strings/configuration, and other resolvable class references—not only a narrow source regex. Equivalent rules prevent domain-to-presentation dependencies, provider SDK leakage, and cross-package private access.

Meaningful owned PHP targets 100% line coverage. For greenfield code, `composer test:coverage` enforces `--min=100`; eligible extractions use the documented floor below. Both produce Clover and HTML reports and fail when the enforced floor is missed. Exclusions are limited to vendor/generated output and files that cannot yield meaningful executable coverage; difficult code is never excluded to improve the number. The 100% result complements rather than replaces assertions, branch/failure tests, mutation testing where valuable, and security/composition evidence.

Product repositories add composition tests proving their selected packages, provider adapters, plugins, and cross-package workflows work together. Distribution packages test dependency resolution but contain no implementation tests of their own.

Host coverage configuration uses one maintained source rule for composed module code, such as a supported `modules/*/src` directory pattern, instead of one hardcoded entry per installed module. Package suites remain authoritative; host aggregation supplies composition evidence and must not become the only place module code is tested.

### Extraction coverage floor

Greenfield modules retain `--min=100`. For code extracted from an existing host, an approved extraction record may start at **80% line coverage**, measured over all meaningful owned PHP. Record the baseline, uncovered risks, owner and follow-up work. Set `test:coverage` to at least 80% and ratchet the enforced minimum upward whenever measured coverage improves; never lower it. Newly written domain rules and security-sensitive paths require full behavioral tests. Extraction does not waive tenancy, authorization, architecture, migration or compatibility checks. A module below 80% must add tests before promotion. Publish the floor and actual report in CI and release evidence; the target remains 100%.

### 24.1 Required repository workflows

Each independent module repository owns these GitHub Actions workflows:

| Workflow            | Required evidence                                                                                                                       |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `install.yml`       | Clean Composer dependency resolution/install, package bootstrap, manifest validation, minimal-host install, and documented quick start  |
| `tests.yml`         | Pest 5 unit/feature/contract/integration suites, architecture and security checks, static analysis, and meaningful owned PHP reports meeting the applicable coverage floor |
| `compatibility.yml` | Declared minimum/current PHP, Laravel, database, Filament/Livewire where applicable, and representative host combinations               |

Provider sandbox, browser, mutation, performance, migration and full composition jobs may be scheduled or release-gated when expensive, but required evidence completes before release. Workflows call the repository's Composer scripts; they do not require a duplicated scripts package. Coverage reports are uploaded as protected artifacts and the default-branch badge links to maintained results.

## 25. Security and compliance

- Validate input at trust boundaries and encode output for its context.
- Apply least privilege to database, queue, storage, provider, package, and operator access.
- Audit security-sensitive reads and privileged mutations without logging secrets or regulated payloads.
- Define data classification, purpose, consent, retention, export, deletion, legal hold, and residency behavior per owning package.
- Scan Composer/npm dependencies and assets and maintain a vulnerability-response policy.
- Threat-model authentication, payments, files, webhooks, automation, and infrastructure capabilities.
- Prevent an optional module, adapter, or presentation package from widening authorization granted by its owning domain.

## 26. Versioning and release lifecycle

Packages use semantic versioning. Their public surface includes documented PHP contracts, configuration keys, commands, routes, APIs, events, permissions, manifest capabilities, registry keys, and extension points.

- Patch releases contain compatible fixes.
- Minor releases add backward-compatible behavior and may deprecate surfaces.
- Major releases contain incompatible changes with migration documentation.
- Deprecations identify replacement and planned removal version.

Each module repository releases independently while applications coordinate compatible version sets through Composer constraints and lockfiles. Compatibility matrices record supported PHP, Laravel, Filament/Livewire where relevant, database, package, provider, and tested Liberu application versions. Compatibility is not assumed merely because code can be installed.

## 27. Worked composition examples

### 27.1 Payments shared by products

```text
liberusoftware/payment-contracts
          |
liberusoftware/payment-core
          |
    +-----+----------------+
    |                      |
payment-stripe       payment-paypal
    |                      |
    +----------+-----------+
               |
        application registry
          /            \
ecommerce-checkout   billing-invoices
```

No product owns Stripe. Ecommerce owns cart/checkout/order policy. Billing owns invoice/collection policy. Payments owns authorization/capture/refund orchestration. Stripe owns translation to and from Stripe.

### 27.2 CMS product ecosystem

```text
project-cms-laravel-filament
├── cms-core
├── cms-content
├── cms-pages
├── cms-media
├── cms-navigation
├── cms-publishing
├── cms-workflows
├── cms-content-api
├── cms-pages-api
├── cms-media-api
├── cms-navigation-api
├── cms-publishing-api
├── cms-workflows-api
├── cms-content-filament
├── cms-pages-filament
├── cms-media-filament
├── cms-navigation-filament
├── cms-publishing-filament
└── cms-workflows-filament
```

A custom application may install content, pages, and API without navigation, workflows, the complete CMS aggregate, or Filament.

### 27.3 Full application composition

```text
Hosting commerce application
├── boilerplate foundation packages
├── cms-content + cms-content-filament
├── cms-media + cms-media-filament
├── ecommerce-catalog + ecommerce-cart + ecommerce-checkout
├── billing-subscriptions + billing-invoices
├── payment-core + payment-stripe
├── control-panel-provisioning
└── selected themes
```

The application is the composition root. It selects bindings, panels, enabled modules, entitlements, providers, and themes while all reusable behavior remains in packages.

## 28. Package implementation process

1. Define one capability, its terminology, owner, data, invariants, consumers, and exclusions.
2. Decide whether it belongs to foundation, shared capability, product, provider, presentation, or distribution.
3. Record dependency direction and package split in an ADR; reject cycles and speculative abstractions.
4. Extract the smallest provider-neutral contract needed by real consumers.
5. Implement core behavior without provider, application, or presentation dependencies.
6. Implement each provider or regional adapter separately and apply shared contract tests.
7. Add presentation packages independently where a surface is required.
8. Add Composer metadata, manifest/lifecycle, migrations, events, policies, telemetry, and documentation.
9. Test installation and operation in a clean Laravel application.
10. Compose and test the package in its primary product repository.
11. Add it to an aggregate distribution only when a supported convenience set is useful.

## 29. Documentation requirements

Every module repository contains a professionally written `README.md` stating purpose, screenshots/examples where useful, category, ownership/maintainers, Composer installation, `/modules` install behavior, dependencies, supported/tested applications, enablement, entitlement expectations, configuration, migrations, permissions, public contracts/events, data ownership, routes/commands/jobs, extension points, provider behavior, security/data classification, telemetry, failure recovery, testing, coverage, changelog/releases, contribution guidance, and upgrade/uninstall instructions.

Module CI generates test coverage in a machine-readable format and a browsable report where the test framework supports it. The README displays the current CI and coverage status/badge and explains how to run the tests locally. Coverage is evidence, not a substitute for meaningful unit, feature, contract, architecture, integration, security, and failure-path tests. Generated HTML coverage output is retained as a CI artifact or release asset and is not normally committed to source.

The README also states that Pest 5 is the canonical runner, lists the local Composer test commands, identifies the shared package-testbench version, and links the install, tests, compatibility, and coverage workflows. Coverage documentation links the [coverage policy](../standards/TESTING.md#13-coverage-policy) and distinguishes the 100% meaningful owned PHP target from alternative evidence for non-executable files.

Repositories document the package map and dependency diagram. Applications document selected packages, bindings, enabled capabilities, panels, providers, themes, and deliberate exclusions. Significant boundary decisions use ADRs.

## 30. Definition of done

### 30.1 Promotion readiness

Before creating or promoting an independent repository, prove from the tracked host path package: approved ownership and dependency direction; no `App\` or private cross-module access; contained persistence; versioned public contracts; independent test execution; architecture and security checks; the applicable §24 coverage floor; and a clean locked install. Record recent boundary changes and resolve any remaining cross-boundary edits before promotion. Repository existence and a release tag are not prerequisites for this gate.

Promotion creates an authoritative source repository; it does not remove the consuming application's committed `/modules` copy or add it to `.gitignore`. Update the locked dependency and tracked copy together.

### 30.2 Release readiness

After promotion, a package is complete when:

- its capability, category, owner, exclusions, dependencies, and manifest are approved;
- it is independently installable and does not depend on `App\\`, an unrelated product, provider implementation, or presentation framework;
- install, enable, disable, upgrade, failure, and recovery paths work where applicable;
- persistence and provider data remain inside their owning package;
- domain behavior and entry points are authorized, tenant-safe, idempotent, and auditable;
- public contracts/events are versioned, documented, and covered by consumer/implementation tests;
- presentation is optional and complies with `THEMES.md`;
- architecture, security, compatibility, migration, and product-composition tests pass;
- its independent Pest 5 suite runs without a host application and meaningful owned PHP meets the applicable §24 coverage floor (100% for greenfield; documented extraction ratchet where eligible);
- logs, metrics, health checks, alerts, runbooks, changelog, and upgrade notes are available;
- the independent GitHub repository, README, CI workflow, generated coverage report, release tag, and tested-host compatibility evidence are available;
- a clean locked install places the module in `/modules`, and the consuming repository has no unexpected Composer-generated diff.

## 31. GitHub issue mapping

Create one epic per package boundary—not automatically one epic per repository. Recommended child issues:

1. Approve capability ownership, package category, terminology, dependency ADR, and exclusions.
2. Scaffold Composer package, namespace, manifest, provider, configuration, and lifecycle.
3. Define public contracts, DTOs, registries, events, and contract tests.
4. Implement domain rules, actions, persistence, policies, audit, and failure behavior.
5. Implement provider/regional adapters with webhook, retry, idempotency, and reconciliation support.
6. Implement optional Filament, Livewire, API, console, and theme extension packages.
7. Add independent-install, architecture, migration, compatibility, security, and product-composition tests.
8. Add telemetry, health checks, operational runbook, README, changelog, adoption example, and upgrade guide.

Each issue states user outcome, owning package, category, dependencies, public surfaces, requirements, acceptance criteria, tests, observability, security/data considerations, migration impact, and explicit exclusions.


## Source-backed reuse review

Before introducing another implementation, review [shared ownership and consolidation](SHARED-MODULES.md) and the [pinned source comparison](SHARED-MODULE-COMPARISON.md). Existing application module copies may differ even when their Composer identities match. Preserve product capabilities and data while resolving those differences.


## Documentation quality contract

A module specification is a capability contract, not a copy of the framework checklist. Put reusable DDD, Laravel, authorization, tenancy, testing, migration, observability and release rules in this architecture document and the relevant language/framework standards. A module page must link to those canonical rules rather than reproducing them.

Each domain module specification must prioritize evidence and capability-specific design:

1. **Evidence status:** identify pinned source repositories/commits and distinguish observed implementation from proposed design. If no source is matched, say so explicitly; never describe a proposal as an existing table, endpoint or behavior.
2. **Persistence:** name the actual or proposed tables, columns, types, nullability, uniqueness, foreign keys, indexes, retention and ownership boundary. Mark every unverified schema as proposed.
3. **Domain model:** define capability-specific aggregates, identifiers, value objects, invariants and lifecycle transitions. Avoid generic sentences that interpolate the feature name into a template.
4. **Application boundary:** list concrete commands, queries, input/output DTOs, authorization policy, transaction boundary, idempotency and concurrency behavior.
5. **Events and integrations:** name event types, payload/version, outbox timing, consumer idempotency and external-provider reconciliation.
6. **Adapters:** describe only the actual or proposed screens, HTTP operations, route ownership, payload fields and error semantics for that adapter. Do not infer endpoints from feature labels.
7. **Verification:** provide capability-specific invariant, authorization, tenancy, concurrency, failure/recovery and migration tests.

Generated documents may share front matter and navigation metadata, but the body must not repeat generic checklists or present mechanically interpolated aspect matrices as implementation detail. When evidence is unavailable, use a short evidence gap with concrete discovery questions and acceptance criteria. Keep the full reusable checklist here and in standards; keep product/module files focused on what differs.
