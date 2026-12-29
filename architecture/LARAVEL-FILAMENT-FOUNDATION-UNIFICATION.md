# Laravel PHP / Filament foundation unification — execution register

**Audit snapshot:** 2026-12-29  
**Programme source:** [Ecosystem Foundation Unification Plan](ECOSYSTEM-FOUNDATION-UNIFICATION-PLAN.md)  
**Tracker:** [Phase 0 Wayfinder #32](https://github.com/liberusoftware/documentation/issues/32)  
**Filament host audit:** [#35](https://github.com/liberusoftware/documentation/issues/35)  
**Filament package baseline:** [#34](https://github.com/liberusoftware/documentation/issues/34)  
**Status:** Scope and execution controls established; audit evidence still in progress. No source consolidation has been performed.

## 1. Scope

This execution register is the Laravel PHP / Filament / Livewire workstream only. It covers Boilerplate plus 18 product Filament hosts. API, Inertia, Rust, Go, Next.js, Nuxt, React Native, Flutter and Dart hosts remain in their own Phase 0 work packages.

| Family | Canonical repository |
|---|---|
| Foundation | [project-boilerplate-laravel-php-filament](https://github.com/liberusoftware/project-boilerplate-laravel-php-filament) |
| Accounting ERP | [project-accounting-erp-laravel-php-filament](https://github.com/liberusoftware/project-accounting-erp-laravel-php-filament) |
| Automation | [project-automation-laravel-php-filament](https://github.com/liberusoftware/project-automation-laravel-php-filament) |
| Banking | [project-banking-laravel-php-filament](https://github.com/liberusoftware/project-banking-laravel-php-filament) |
| Billing | [project-billing-laravel-php-filament](https://github.com/liberusoftware/project-billing-laravel-php-filament) |
| Browser Game | [project-browser-game-laravel-php-filament](https://github.com/liberusoftware/project-browser-game-laravel-php-filament) |
| CMS | [project-cms-laravel-php-filament](https://github.com/liberusoftware/project-cms-laravel-php-filament) |
| Control Panel | [project-control-panel-laravel-php-filament](https://github.com/liberusoftware/project-control-panel-laravel-php-filament) |
| CRM | [project-crm-laravel-php-filament](https://github.com/liberusoftware/project-crm-laravel-php-filament) |
| Ecommerce | [project-ecommerce-laravel-php-filament](https://github.com/liberusoftware/project-ecommerce-laravel-php-filament) |
| Genealogy | [project-genealogy-laravel-php-filament](https://github.com/liberusoftware/project-genealogy-laravel-php-filament) |
| Healthcare | [project-healthcare-laravel-php-filament](https://github.com/liberusoftware/project-healthcare-laravel-php-filament) |
| Liberu Platform | [project-liberu-official-laravel-filament](https://github.com/liberusoftware/project-liberu-official-laravel-filament) |
| Maintenance | [project-maintenance-laravel-php-filament](https://github.com/liberusoftware/project-maintenance-laravel-php-filament) |
| Music DAW | [project-music-daw-laravel-php-filament](https://github.com/liberusoftware/project-music-daw-laravel-php-filament) |
| Music Label | [project-music-label-laravel-php-filament](https://github.com/liberusoftware/project-music-label-laravel-php-filament) |
| Real Estate | [project-real-estate-laravel-php-filament](https://github.com/liberusoftware/project-real-estate-laravel-php-filament) |
| SAP | [project-enterprise-sap-laravel-php-filament](https://github.com/liberusoftware/project-enterprise-sap-laravel-php-filament) |
| Social Network | [project-social-network-laravel-php-filament](https://github.com/liberusoftware/project-social-network-laravel-php-filament) |

Legacy short names such as `project-crm-laravel-filament` found in older docs must be handled as aliases only after repository existence and source identity are verified. This is especially important for the SAP and newer Banking/Healthcare/Music Label naming variants.

## 2. Canonical ownership rules

1. **Boilerplate** owns domain-neutral application/runtime foundation, module runtime, generic identity/security primitives, tenancy infrastructure, authorization primitives, audit infrastructure, settings, observability, queues/jobs infrastructure, notifications and developer tooling.
2. **Shared capability repositories** own reusable business capability behavior only where invariants/data lifecycle are common and at least two real consumers are evidenced.
3. **Product repositories** own their bounded-context entities, persistence, invariants, policies, calculations and workflows.
4. **Filament/Livewire adapters** own UI registration, page/resource/widget/action/form/table presentation and mapping to application commands/queries; they do not become the canonical owner of domain behavior.
5. **Applications** compose packages and adapters. They must not contain a second copy of a canonical shared runtime.
6. Package installation, runtime enablement, user authorization and commercial entitlement are separate controls.

Dependency direction: product host and presentation adapter -> public capability contract/core -> Boilerplate foundation. Foundation never imports a product namespace; shared cores never depend on consumers; no direct cross-module table writes.

## 3. Foundation profile to verify in Boilerplate

The following are audit candidates, not claims that each capability is currently present or safe:

- Application Core / Runtime and lifecycle diagnostics.
- Module Manager: manifest schema, discovery, dependency graph, compatibility, enable/disable, lifecycle hooks and diagnostics.
- Settings/configuration, precedence and secret references.
- Identity Core, sessions/devices, MFA/passkeys and identity adapters.
- Organizations/Teams membership and tenant context propagation.
- Roles/Permissions policy evaluation primitives.
- Audit and security event infrastructure.
- API Access, webhooks and integration delivery.
- Scheduler/queues and notifications.
- Localization, currency context and search.
- Files/media, import/export and feature flags.
- Observability/health/metrics/tracing and analytics transport.
- Theme support and Filament presentation integration.
- Testbench/factories, architecture checks, quality scripts and reusable CI workflows.

Each item must be classified as canonical and implemented, canonical but incomplete, duplicated, adapter-only, planned, or not present. Do not create a new package solely because a name appears in this list.

## 4. Cross-product capability ownership boundaries

| Capability / domain | Canonical owner | Consumer rule |
|---|---|---|
| General workflow/rules/approval execution | Automation | Other products provide domain triggers, actions and approval policy. |
| Merchant payment intents/capture | Payment Core (per approved shared contract) | Billing/Ecommerce consume; Banking ledger and transfers remain separate. |
| Subscriptions, usage rating, invoices, credits | Billing | Other products emit commercial facts and consume billing contracts. |
| General ledger, posting and financial statements | Accounting ERP | Operational products emit posting contracts; they do not write GL tables. |
| Customer relationship and sales lifecycle | CRM | Other domains retain their own patient, artist, employee, player or property-party records. |
| Commerce catalogue, cart, orders, fulfilment, returns | Ecommerce | Keep distinct from subscriptions, service catalogues and game inventories. |
| Infrastructure provisioning/runtime state | Control Panel | Billing owns commercial subscription/entitlement state. |
| Maintenance work orders and service history | Maintenance | Accounting owns financial fixed-asset records. |
| Editorial publishing | CMS | Social Network owns posts, graph and feeds. |
| Regulated account/transfer/ledger | Banking | Must not be replaced with merchant Payment Core. |
| Patient, clinical, consent and medical records | Healthcare | Must not use CRM contacts as patient master. |
| Family-history persons, evidence and relationships | Genealogy | Not CRM contacts or workforce people. |
| Artist/rights-holder relationships, repertoire and royalties | Music Label | Uses CRM relationships only where a relationship workflow contract fits. |
| Audio engine, sessions, takes and musical asset lineage | Music DAW | Label may consume approved master handoff, not DAW internals. |
| Property/listings/valuations/offers/tenancy | Real Estate | Uses CRM relationship and Maintenance work order contracts as appropriate. |
| Enterprise suite composition/read models | SAP | Composes owner systems; no forked transactional ledgers/orders/workflows. |
| Social graph/posts/feeds/moderation | Social Network | Does not reuse CMS editorial lifecycle as its own feed model. |
| Game worlds/progression/game economy | Browser Game | Not Banking money or enterprise stock. |
| Liberu product/marketplace operations | Liberu Platform | Does not duplicate Module Manager, Billing entitlements or Automation runtime. |

## 5. Phase 0 execution sequence for Filament

| Order | Work package | Issue | Dependency / gate | Required result |
|---:|---|---|---|---|
| 1 | Governance and exact repository register | #33 | None | Pin 19 hosts and module sources with maintainers/evidence policy. |
| 2 | Host and lifecycle audit | #35 | #33 inventory baseline; host inventory can proceed in parallel | 19 host scorecards, module/Filament/security/lifecycle evidence. |
| 3 | Composer/runtime duplication baseline | #34 | #33; coordinate with #35 | Reproducible package identity/source hash and divergence inventory. |
| 4 | Shared module identities/releases/consumers | #40 | #34, #35 plus technology package audits | Canonical capability registry and release-contract status. |
| 5 | Cross-product capability ownership | #41 | #34, #35, #40 | Approved owner/consumer matrix, dependency graph and ADRs. |
| 6 | Security/tenancy/disablement/migration risk | #42 | #35, #40 and relevant API/technology evidence | Risk register and explicit safety gates. |
| 7 | Consolidated Phase 0 and Phase 1 backlog | #43 | #33–#42 complete | Evidence-linked review, sign-off and approved implementation issues. |

No package consolidation is authorized by this sequence. Phase 1 starts only after #43 completion and separate owner-approved implementation issues.

## 6. Evidence requirements and scorecard

For each repository, pin commit SHA and capture:
- Repository metadata, default branch, visibility, archive status and last activity.
- `composer.json`, `composer.lock`, PHP/Laravel/Filament/Livewire versions and constraints.
- Source and module paths with per-file/tree hashes; distinguish application source from `vendor/`, generated files and symlinks.
- Package coordinates, source refs, tags/releases, autoload maps, service providers and Composer discovery.
- Bootstrap, routes, middleware, config, commands, events, jobs, schedules, policies, migrations, models and seeders.
- Filament panel providers, panels, resources, pages, widgets, clusters, custom components, actions, forms, tables, tenancy and authorization registrations.
- Tests for boot, enable/disable, dependency failure/recovery, tenancy, authorization and data migration.
- CI, static analysis, dependency/security scans, test commands/results, coverage, install/upgrade, deployment and rollback evidence.

Score each category 0–3: 0 absent/unknown; 1 scaffold or undocumented; 2 implemented but incomplete/unverified; 3 implemented with tests and CI evidence. Keep evidence links beside each score; an inaccessible repository is Unknown, not zero.

## 7. Risk-priority order

1. Module Manager and application lifecycle.
2. Identity/session/MFA and account recovery.
3. Tenancy, Organizations/Teams, Roles/Permissions.
4. Audit integrity, API Access and Webhooks.
5. Integrations, credentials/secrets and Settings.
6. Scheduler/Queues, idempotency and Notifications.
7. Localization, Currency Context and Search.
8. Files/Media, Import/Export and Feature Flags.
9. Analytics/Observability and Theme Support.
10. Lower-risk presentation-only drift.

This is risk-order for investigation, not permission to replace the package implementation.

## 8. Phase 1 adoption rule (future gate only)

For each approved package, the canonical owner must publish a versioned package with an explicit compatibility range, migration guide, conformance tests and deprecation policy. Adopt first in one pilot product, compare behavior/data, run install/upgrade/rollback tests, then migrate remaining consumers in waves. Preserve legacy APIs through explicit compatibility adapters for a declared sunset period. Do not do multi-writer cutovers against shared tables.

## 9. Current observations and limitations

- The canonical repository register describes 18 product families plus Boilerplate and names the Filament hosts; the live repository naming pattern uses `-laravel-php-filament` for most product hosts.
- Repository search confirmed all 19 named Filament host repositories; this establishes repository presence, not source completeness or implementation parity.
- The existing implementation-status document dated 2026-12-29 says Banking, Healthcare and Music Label Filament/API roots were README-only at its pinned audit refs. Refresh their HEAD trees before treating this as current.
- Existing historic package duplication figures (133 repeated identities, 89 matching variants, 44 divergent variants, 70 compatibility symlinks) come from a 14-repository legacy Laravel scan. They are not a new 19-host Filament baseline.
- The present audit has not run Composer installs, PHPStan/Psalm, Pint, Pest/PHPUnit, database migrations or runtime smoke tests. Those results must not be inferred.
- The GitHub connector's recursive repository-tree and bulk file inspection calls were constrained in this execution. Record exact inaccessible evidence rather than fabricating path inventories.

## 10. Next deliverables

The audit work package #35 defines the authoritative host audit scope and acceptance criteria; #34 defines package identity and source-diff scope. When completed, publish:
- `architecture/filament-host-audit.json`
- `architecture/FILAMENT-HOST-AUDIT.md`
- `architecture/filament-package-inventory.json`
- `architecture/FILAMENT-PACKAGE-BASELINE.md`
- Updated source mapping, ownership/consumer matrix, ADR index and #43 Phase 1 backlog.



---

## 11. Preliminary source audit — pinned findings (2026-12-29)

This is an initial repository-tree and manifest inspection. It is not the final host scorecard, a full nested-tree comparison, or a test/security verification. Refs are pinned where recorded below.

### 11.1 Repository state

All repositories below use `main`. The 19 current canonical names were checked against the connected GitHub organization. Sixteen have substantial Laravel application root structure (including `app/`, `bootstrap/`, `composer.json`, `composer.lock`, `database/`, `modules/`, `routes/` and `tests/`); three are README-only at the root.

| Product | Repository | Initial root classification |
|---|---|---|
| Boilerplate | [project-boilerplate-laravel-php-filament](https://github.com/liberusoftware/project-boilerplate-laravel-php-filament/tree/main) | Application host + foundation candidate |
| Accounting ERP | [project-accounting-erp-laravel-php-filament](https://github.com/liberusoftware/project-accounting-erp-laravel-php-filament/tree/main) | Application host with modules |
| Automation | [project-automation-laravel-php-filament](https://github.com/liberusoftware/project-automation-laravel-php-filament/tree/main) | Application host with modules |
| Banking | [project-banking-laravel-php-filament](https://github.com/liberusoftware/project-banking-laravel-php-filament) | **README-only** |
| Billing | [project-billing-laravel-php-filament](https://github.com/liberusoftware/project-billing-laravel-php-filament/tree/main) | Application host with modules |
| Browser Game | [project-browser-game-laravel-php-filament](https://github.com/liberusoftware/project-browser-game-laravel-php-filament/tree/main) | Application host with modules |
| CMS | [project-cms-laravel-php-filament](https://github.com/liberusoftware/project-cms-laravel-php-filament/tree/main) | Application host with modules |
| Control Panel | [project-control-panel-laravel-php-filament](https://github.com/liberusoftware/project-control-panel-laravel-php-filament/tree/main) | Application host with modules |
| CRM | [project-crm-laravel-php-filament](https://github.com/liberusoftware/project-crm-laravel-php-filament/tree/main) | Application host with modules |
| Ecommerce | [project-ecommerce-laravel-php-filament](https://github.com/liberusoftware/project-ecommerce-laravel-php-filament/tree/main) | Application host with modules |
| Genealogy | [project-genealogy-laravel-php-filament](https://github.com/liberusoftware/project-genealogy-laravel-php-filament/tree/main) | Application host with modules |
| Healthcare | [project-healthcare-laravel-php-filament](https://github.com/liberusoftware/project-healthcare-laravel-php-filament) | **README-only** |
| Liberu Platform | [project-liberu-official-laravel-filament](https://github.com/liberusoftware/project-liberu-official-laravel-filament) | Application host; **private repository** |
| Maintenance | [project-maintenance-laravel-php-filament](https://github.com/liberusoftware/project-maintenance-laravel-php-filament/tree/main) | Application host with modules |
| Music DAW | [project-music-daw-laravel-php-filament](https://github.com/liberusoftware/project-music-daw-laravel-php-filament/tree/main) | Application host with modules |
| Music Label | [project-music-label-laravel-php-filament](https://github.com/liberusoftware/project-music-label-laravel-php-filament) | **README-only** |
| Real Estate | [project-real-estate-laravel-php-filament](https://github.com/liberusoftware/project-real-estate-laravel-php-filament/tree/main) | Application host with modules |
| SAP | [project-enterprise-sap-laravel-php-filament](https://github.com/liberusoftware/project-enterprise-sap-laravel-php-filament/tree/main) | Application host with modules |
| Social Network | [project-social-network-laravel-php-filament](https://github.com/liberusoftware/project-social-network-laravel-php-filament/tree/main) | Application host with modules |

**Important:** “Application host with modules” is only a root-tree classification. It does not prove the modules contain substantive behavior, that their dependencies resolve, or that tests pass. Do not describe these 16 as feature-complete. Banking, Healthcare and Music Label need a provisioning/source decision before any package adoption plan can include them as working hosts. Liberu Platform's private visibility means its content can only be audited through the authorized connection; it must not be treated as a public template consumer.

### 11.2 Pinned commit evidence

The following commit refs were captured during this pass:

| Repository | HEAD commit |
|---|---|
| Boilerplate | `2be5ceb2c48dfe2e65bafaf2dc10707f980eaf66` |
| Accounting ERP | `ca50cd92ebe244a5cffa5d02fd6290345e8bb816` |
| Automation | `f31eac5219dc4317e07bdbfbd120c2456b74f16d` |
| Billing | `f11120a66219896d3e9dd39f87e25edcb52c7942` |
| CRM | `70231eb36e6f7f6d87bd6b2774cb6db07bc19baf` |

All five returned the same family-list documentation commit subject, suggesting a synchronized metadata commit. It is not evidence that their application code is identical. Capture the remaining 14 HEAD refs before the final inventory is marked complete.

### 11.3 Boilerplate manifest and module baseline

At Boilerplate commit `2be5ceb2c48dfe2e65bafaf2dc10707f980eaf66`:

- `composer.json` declares PHP `^8.5`, Laravel Framework `^13.38.0`, Filament `^5.11.0` and Livewire `^4.4.8`.
- It requires distinct Filament/Livewire integration packages for Identity Core, Localization Core, Module Manager, Organizations/Teams, Roles/Permissions, Sessions/Devices, Settings and Theme Support.
- The root `modules/` directory contains 51 module directories, including both core/domain-neutral folders and Filament/Livewire-specific adapters.
- Composer autoload at root maps `App\\`, database factories and seeders; the inspected manifest does not show a root PSR-4 mapping for the entire `modules/*/src` tree.
- The manifest declares 28 Git VCS repositories for a number of module packages and integrations, including both generic and Filament-specific package identities.
- Root contains `phpstan.neon`, `phpunit.xml`, `pint.json`, `rector.php`, `tests/`, `scripts/`, Docker and Kubernetes configuration. Presence is not a passing result.

This reveals a key architecture question to resolve before migration: **what is the source-of-truth relationship between the 51 in-tree modules, separately published Composer packages, and the Filament/Livewire adapter packages?** For each capability, the audit must prove whether the local folder is (a) canonical source, (b) a package mirror, (c) a compatibility shim, (d) a product-specific implementation, or (e) stale/duplicate code. No blanket extraction from `/modules` should happen until this map is complete.

### 11.4 Initial cross-host manifest signals

The inspected Boilerplate, Accounting ERP, Automation, CMS and CRM manifests show a common baseline of PHP `^8.5`, Laravel `^13.38.0`, Filament `^5.11.0` and Livewire `^4.4.8` where present. They also declare many Liberu Composer packages, with product-specific package sets.

Notable evidence:
- Accounting ERP declares a large product-specific package surface with paired `-filament` and `-livewire` packages across its accounting modules, while also depending on shared packages such as Identity Core, Localization Core, Module Manager, Organizations/Teams, Roles/Permissions, Sessions/Devices, Settings and Theme Support.
- CRM similarly declares broad product-specific CRM package pairs and a broad shared capability set (including Activity/Comments, Analytics, API Access, Audit, Currency Context, Developer Experience, Feature Flags, Files/Media, Identity, Import/Export, Integrations, Localization, Module Manager, Notifications, Observability, Organizations/Teams, Profiles, Roles/Permissions, Scheduler/Queues, Search, Sessions/Devices, Settings, Theme Support, Two-Factor Authentication and Webhooks).
- CMS and CRM show PSR-4 autoload entries and/or classmap rules for selected in-tree module folders. This is a distinct loading mechanism from Composer package dependencies and must be checked for namespace overlap and duplicate class registration.
- Boilerplate declares several VCS repositories under `module-*` URLs while Composer package names use `liberusoftware/*`. Keep repository source URL, package identity and code ownership as separate inventory fields.

These observations are candidates for the package/host comparison, not yet proof of duplicate code or unsafe runtime behavior.

### 11.5 Priority findings for the next audit pass

| Priority | Finding to verify | Why it matters |
|---|---|---|
| Critical | Three README-only product hosts | They cannot yet consume or validate the shared foundation as real application hosts. |
| High | Boilerplate's 51 in-tree modules versus Composer packages and adapters | Ambiguous source ownership can cause drift, duplicate classes and split release authority. |
| High | Product hosts combine Composer packages with local `modules/` and classmap/PSR-4 entries | Must prove there is no duplicate registration, class shadowing or hidden fork. |
| High | Shared package versions appear as broad `^1.0` constraints | Need lockfile commit refs and package compatibility policy; version range alone does not prove compatible APIs. |
| High | Filament/Livewire adapters are separately versioned from capability cores | Need explicit core/adapter compatibility contracts and conformance tests. |
| Medium | Root static-analysis/test configuration exists across hosts | Need actual CI workflow results, not config-file presence. |
| Medium | Boilerplate contains both framework-neutral modules and UI-specific adapters | Keep domain/core behavior independent from Filament presentation packages. |

### 11.6 Next audit actions

1. Capture the remaining HEAD commit SHAs and metadata for all 19 repositories, including private Liberu Platform through the authorized connection.
2. Fetch and compare every `composer.json` and `composer.lock` in a machine-readable report; extract dependency names, versions, source refs, platform requirements, path/VCS repositories, autoload and package-discovery settings.
3. Enumerate each host's `modules/`, `app/`, `bootstrap/`, Filament panel provider and workflow directories; compare module directory hashes and namespace declarations to package sources.
4. Audit the 51 Boilerplate module directories individually for manifests, service providers, migrations, tests, UI adapter dependencies and lifecycle hooks.
5. Trace the most central packages first: Module Manager, Identity Core, Organizations/Teams, Roles/Permissions, Tenancy, Audit, API Access, Settings, Sessions/Devices, Localization, Notifications, Scheduler/Queues, Search, Webhooks and Integrations.
6. Inspect module enable/disable code and tests; do not claim optional-module isolation based on config names or UI toggles alone.
7. Run no migrations or runtime-changing commands during this evidence pass. Build/test checks should be executed in isolated CI or disposable environments and recorded separately.
8. Update #34/#35 and this register with immutable evidence and create only source-owner follow-up issues once divergence is confirmed.

