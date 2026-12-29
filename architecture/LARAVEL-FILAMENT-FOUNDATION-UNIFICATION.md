# Laravel PHP / Filament foundation unification — execution register

**Audit snapshot:** 2026-12-29  
**Programme source:** [Ecosystem Foundation Unification Plan](ECOSYSTEM-FOUNDATION-UNIFICATION-PLAN.md)  
**Tracker:** [Phase 0 Wayfinder #32](https://github.com/liberusoftware/documentation/issues/32)  
**Filament host audit:** [#35](https://github.com/liberusoftware/documentation/issues/35)  
**Filament package baseline:** [#34](https://github.com/liberusoftware/documentation/issues/34)  
**Status:** Scope and execution controls established; audit evidence still in progress. No source consolidation has been performed.
**Phase 0 findings/backlog:** [Laravel PHP / Filament Phase 0 report](LARAVEL-FILAMENT-PHASE-0-FINDINGS-AND-BACKLOG.md)  
**Machine-readable inventories:** [Composer lock graph](data/laravel-filament-composer-lock-inventory.csv) · [51-module structural inventory](data/boilerplate-module-structure-inventory.csv)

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



## 12. Completed pinned inventory and Composer baseline — 2026-12-29

### 12.1 All 19 repository HEAD refs

Every repository below was resolved to its `main` HEAD commit and pinned. The SHAs are the audit anchors; later branch movement must not silently alter the evidence set.

| Family | Repository | Pinned HEAD |
|---|---|---|
| Boilerplate | `project-boilerplate-laravel-php-filament` | `2be5ceb2c48dfe2e65bafaf2dc10707f980eaf66` |
| Accounting ERP | `project-accounting-erp-laravel-php-filament` | `ca50cd92ebe244a5cffa5d02fd6290345e8bb816` |
| Automation | `project-automation-laravel-php-filament` | `f31eac5219dc4317e07bdbfbd120c2456b74f16d` |
| Banking | `project-banking-laravel-php-filament` | `0960b7eaacb40571a87a7f503f274da5eb5bf383` |
| Billing | `project-billing-laravel-php-filament` | `f11120a66219896d3e9dd39f87e25edcb52c7942` |
| Browser Game | `project-browser-game-laravel-php-filament` | `39c6c1cfa1f68867726ae8c2bb79d2d6255d7be3` |
| CMS | `project-cms-laravel-php-filament` | `232fe2590b7c7834d18440a1ee46da1768f63396` |
| Control Panel | `project-control-panel-laravel-php-filament` | `7472e80a49bb55fc2b8dcfec55cbff97ad2fbdc7` |
| CRM | `project-crm-laravel-php-filament` | `70231eb36e6f7f6d87bd6b2774cb6db07bc19baf` |
| Ecommerce | `project-ecommerce-laravel-php-filament` | `1552710a4766eddbf0fa00c44bc191673adf6327` |
| Genealogy | `project-genealogy-laravel-php-filament` | `070447c99f667df4360a0248a7a7d06563f4ed07` |
| Healthcare | `project-healthcare-laravel-php-filament` | `5975ae87ee753af1732a66fc3a2f2bc4f48daa7c` |
| Liberu Platform | `project-liberu-official-laravel-filament` | `3ee5937546a990d43540682b5c9082a9f462d04e` |
| Maintenance | `project-maintenance-laravel-php-filament` | `7ec686b63a2a940b92e5eb1ff9066c8ab1a96a92` |
| Music DAW | `project-music-daw-laravel-php-filament` | `c3db65b51843992f9a78a89f4f59d33e41a375db` |
| Music Label | `project-music-label-laravel-php-filament` | `81ade9ff516ad53bef183f359fc8d7d422a363b6` |
| Real Estate | `project-real-estate-laravel-php-filament` | `efe3f8cea0dadd32e136df1eaad836cb0a7ba2db` |
| SAP | `project-enterprise-sap-laravel-php-filament` | `02f2d9095667b2adf9fb25ba62fecef10efdfe0d` |
| Social Network | `project-social-network-laravel-php-filament` | `60c346ed66e6d3976b5415e8524aa7ff02881458` |

The first five previously recorded SHAs were retained. The remaining fourteen were fetched directly from GitHub commit endpoints. Most product-family HEADs resolve to the shared documentation-only family-list commit on 2026-12-27; Banking has a later README commit (2026-12-28), and the private Liberu Platform ref is older (2026-11-14). This is a commit-history observation, not proof of code synchronization.

### 12.2 Composer manifest and lockfile coverage

At the pinned HEAD refs, `composer.json` and `composer.lock` were fetched and parsed for 16 hosts. Banking, Healthcare and Music Label return 404 for both files at their pinned refs, consistent with their README-only root classification. These three are **not Composer applications at the audit ref** and must be treated as provisioning decisions, not failed dependency resolutions.

| Host | PHP / Laravel / Filament / Livewire constraints | Liberu direct requirements | VCS/path repositories | Lock packages (+ dev) | Composer/lock blob SHAs |
|---|---|---:|---:|---:|---|
| Boilerplate | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 63 | 28 | 255 (+60) | `ae803ff8bd41a21a125044e5848c4fcd9dbc09e7` / `344f9958a1afbe3f8af2d874ee516956a9cbe4e2` |
| Accounting ERP | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 484 | 1 | 693 (+60) | `b4e101185d9c7531fb22f0be28acd66a9213b9ba` / `e44558cb0588ba7006e6d08753d6842bc9ee7725` |
| Automation | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 109 | 14 | 301 (+60) | `51bf4405ceb844f7148739d8b51ccbcc2bc7c1d2` / `db310b5eb81e197947bfce4c098e78f4593f4df3` |
| Billing | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 149 | 26 | 366 (+67) | `3c65b05fd4071f95d08784e8cc73eb56f4ccd5b1` / `d0f9b96e8662043620b620fd342c7f786b4f4660` |
| Browser Game | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 109 | 15 | 301 (+60) | `79b90f1cfcd72495b2730d4ddae69a17bf872518` / `2b5ad824948b0633768bcfca8dcc053c2ffaca6a` |
| CMS | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 285 | 0 | 456 (+70) | `2e7dbee2291a435cbe456a35081e7cdc5e784679` / `030f42664f6bd74d100e1b86b03d0d7ede002313` |
| Control Panel | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 185 | 0 | 377 (+60) | `81e66a70cfb11d4cfa4875a0769d9f0806c2e74e` / `c5f3cddb1792c5e677c6f6aec3e0e7a483a8b8af` |
| CRM | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 518 | 12 | 700 (+59) | `cb06b4e7ca78fe2a634d7a379efa431f9c2948c9` / `1e0fef09791f6257115e1eedda8133d118cb7eed` |
| Ecommerce | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 29 | 23 | 206 (+43) | `dfc5e04ba846dc657710d849591b7a5b6759c46b` / `fe28131ccf0930afe409cf902c3edc7aebbb204c` |
| Genealogy | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 123 | 0 | 319 (+60) | `89af4cda7811ddc2f847e7f90ab18788390d69b1` / `59307632b8cb45743d94880e5fac3260d5afcf23` |
| Liberu Platform | `^8.5 / ^13.8 / ^5.0 / no direct Livewire requirement` | 0 | 0 | 109 (+58) | `bdfef8982c2666956c19e3f13ed869afcec187b1` / `2d518fb838ca2a5542b07e9eb3b74392e245febe` |
| Maintenance | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 111 | 0 | 303 (+60) | `ee8e1268004487458ee1ac1bb1a9a60c3875c347` / `0d126f51fcfa8ae467bfe56f5fac326f417b39b6` |
| Music DAW | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 56 | 0 | 248 (+60) | `757d65065e1296eec582fbcad5e53be7a6711e7f` / `521b7342c44bdb1f4eb1936276de1ca7da451f8b` |
| Real Estate | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 205 | 18 | 423 (+59) | `65065fa1828183019ac7aa7fefc15b05985453d6` / `d76809f671a593a45d2ba11b434dcbc67ced0dc0` |
| SAP | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 60 | 14 | 262 (+60) | `65f7c3599134426a46080cfbdacf72fb52940a7e` / `7d4afbfe4b97d6353dc75752e02cd2236f322fe6` |
| Social Network | `^8.5 / ^13.38 / ^5.11 / ^4.4.8` | 110 | 0 | 302 (+60) | `351fa40b33c6f127d44e0146cc225d20cf4322fe` / `519829e03263a7860ae4c0c5578db30f2c1dad4a` |

The values above are direct `require` constraints, repository declaration counts, and lock package counts. They are not a Composer install result. Lock package counts include transitive dependencies; “Liberu direct requirements” counts only root `require` keys beginning `liberusoftware/`. The Liberu Platform baseline is materially older than the common product-host baseline and needs an explicit compatibility/adoption decision.

### 12.3 First cross-host lockfile findings

Across the 15 product hosts using the common PHP/Laravel/Filament/Livewire constraints (excluding Liberu Platform), the sampled lockfiles resolve the framework packages to Laravel Framework `v13.48.0`, Filament `v5.12.6` and Livewire `v4.4.13`. This confirms a common resolved framework set in the inspected locks, not complete application compatibility.

Shared foundation package versions are not perfectly uniform:
- `identity-core-filament` appears at `1.8.3` or `1.8.4` in the inspected product locks.
- `organizations-teams` appears at `1.16.0` or `1.16.1`.
- Other sampled central package versions (Module Manager `1.10.5`, Module Manager Filament `1.12.3`, Roles/Permissions `1.10.3`, Tenancy `1.3.3`, Audit `1.12.1`) are consistent where included.
- The Billing and Accounting hosts have especially large product-specific dependency graphs (366 and 693 production lock packages respectively); CRM has 700. This scale makes a dependency graph and module-to-package crosswalk essential before attempting consolidation.

Autoload evidence shows host-specific source overlays:
- Accounting ERP maps an SDK and six theme namespaces into local source directories.
- Billing maps `App\\Modules\\` to `modules/billing-extensions/src/` and uses a classmap of 44 entries.
- CMS maps four `Liberu\\Cms\\*` namespaces into local module source directories.
- CRM maps five theme namespaces and two CRM module namespaces locally and has a classmap of two entries.
- Browser Game has a classmap of 34 entries.
- Other inspected hosts mostly use the standard App/Database PSR-4 mappings and no root classmap.
These overlays must be compared to installed package namespaces and registration behavior; their presence alone does not establish duplication.

### 12.4 Phase 0 inventory status and blockers

- Repository HEAD inventory: **19/19 pinned**.
- Composer manifest + lock inventory: **16/19 pinned hosts inspected**; three README-only hosts have neither file at their pinned ref.
- Composer dependency graph: initial lock metadata captured for all 16 Composer hosts; detailed package-by-package version/source-ref comparison is still required across the full graph.
- No Composer install, dependency resolution, tests, migrations or runtime boot was executed in this pass.
- Next: finish the all-package lock comparison; enumerate and inspect all 51 Boilerplate modules and corresponding package repositories; then trace canonical source ownership and adapter boundaries.


## 13. Boilerplate module and lifecycle audit — pinned evidence (2026-12-29)

### 13.1 The 51 tracked module directories are exact package checkouts

At Boilerplate HEAD `2be5ceb2c48dfe2e65bafaf2dc10707f980eaf66`, all 51 entries under `modules/` were enumerated. For every directory, the matching package and exact source reference were taken from the pinned `composer.lock`; the local directory entries were compared with the package repository's root entries at that source reference. Every comparison had the same entry names and blob/tree SHAs (51/51). This is an exact tree-content match at the inspected refs, not merely matching version strings.

**Interpretation:** treat these as tracked source checkouts of independently versioned Composer packages, installed into the agreed `modules/{name}` location by the Liberu Composer Installer. They are not evidence of 51 separate forks. Future divergence should be detected by repeatable tree comparison. The Module Manager package itself and its Filament adapter are separate packages installed through Composer; neither appears as a tracked directory in the 51-entry root listing at this ref.

### 13.2 Module inventory and switchability classification

All 51 tracked `module.json` manifests were inspected. None explicitly declares `module_type: "feature"`; the Module Manager's `Manifest::isFeature()` defaults an omitted type to `infrastructure`. Therefore all 51 are treated as infrastructure by the current Module Manager, regardless of the separate `category` value (foundation, capability, adapter or presentation).

The manifest defaults are mixed: most are `default_enabled: true`, while optional adapters such as Analytics Google/Meta and Localization MyMemory are false. The Module Manager's Filament page lists and switches only feature modules; it intentionally refuses changes to infrastructure. This means the 51 Boilerplate modules are not admin-switchable through that page. If some adapter or optional integration is intended to be a runtime feature, it needs an explicit `module_type: "feature"` and a safe lifecycle contract, not just `category: "adapter"` or `default_enabled: false`.

### 13.3 Module Manager behavior and documentation mismatches

Pinned source inspection of `liberusoftware/module-manager` at `124a79ac695c8ab46f8bf772454bfffc06c992f7` found:
- Discovery reads manifests from configured module paths and Composer-installed `liberu-module` paths, checks duplicate package names/capabilities, and prefers the checked-out module when the same package is installed separately.
- Dependency resolution uses manifest package/capability requirements, checks versions, orders providers, and rejects missing dependencies/cycles.
- `module_activations` stores administrator choices in the database; `ModuleManagement` validates the next boot before accepting a change and refuses to disable required modules or dependencies.
- Default behavior is fail-fast. Optional failure isolation is opt-in; it catches provider `register()` exceptions, but cannot isolate exceptions raised during Laravel's later provider `boot()` phase.
- The Filament adapter checks the `manageModules` Gate both for page access and before actions. The host must define the Gate; Boilerplate defines it as `User::isAdmin()`.

**Confirmed inconsistencies requiring correction:**
1. `module-manager/module.json` declares `default_enabled: true`, while its README says “Enabled by default: no”.
2. `module-manager-filament/module.json` also declares `default_enabled: true`, while its README says “Enabled by default: no”.
3. `config/modules.php` says installed packages are disabled by default, but `ModuleRegistry::resolve()` selects any manifest with `default_enabled: true`. The manifest is the effective source in the inspected code.
4. The Module Manager README says the package includes 3 test files; the pinned repository has 5 unit test files. This is documentation drift, not a test execution result.

### 13.4 Critical host integration gap: database activation is not used for Filament plugin resolution

Boilerplate's `ModuleManagerServiceProvider` reads `ModuleActivations::all()` and applies database choices to the runtime module selection. However, host class `app/Filament/ModulePlugins.php` resolves the registry using only `config('modules.enabled')` and `config('modules.disabled')`; it does not apply the database activation choices.

Consequently, the module provider lifecycle and Filament plugin lifecycle can disagree after an administrator enables/disables a feature module. A disabled module's Filament plugin may still be registered, or an enabled module's plugin may remain absent, depending on its manifest defaults and static config. This needs a shared resolved selection service that applies the same activation state for provider boot and every Filament panel, with regression tests for both default-enabled and default-disabled feature modules.

### 13.5 Critical lifecycle gap: Laravel package discovery bypasses Module Manager for Tenancy

Boilerplate root `composer.json` has `extra.laravel.dont-discover: []`. The separately published `liberusoftware/tenancy` package declares `extra.laravel.providers: [Liberu\\Foundation\\Tenancy\\TenancyServiceProvider]`. The Module Manager's own README and `module:validate --strict` explicitly require hosts to add such providers to `extra.laravel.dont-discover`; otherwise Laravel package discovery registers the provider outside the module lifecycle.

The Filament UI refuses to switch an auto-discovered provider because it knows the package would still register. But an environment/config disabled list does not suppress Laravel's Composer package discovery. At this pinned Boilerplate ref, the strict validation condition is statically unmet for Tenancy. Do not claim that Tenancy can be disabled safely until the provider is excluded from Laravel discovery and `module:validate --strict` passes.

### 13.6 Tenancy and Organizations/Teams are not yet framework-neutral foundation cores

The package named `liberusoftware/tenancy` has direct Composer requirements on Filament, Jetstream and Spatie Permission. Its core classes directly use:
- `Filament\\Facades\\Filament` and Filament's `TenantSet` event;
- `Laravel\\Jetstream\\Jetstream` for the team model;
- Spatie permission team-context functions/middleware.

The `TenancyServiceProvider` itself only registers scoped `TenantState`, but `TenantContext`, `BelongsToTeam`, `IsTenantModel` and `SwitchTeam` embed those framework assumptions. Split the framework-neutral tenant identity/context and tenant scoping contract from Filament tenant resolution, Jetstream team-model integration and Spatie permission-team integration, or explicitly classify the current package as a Laravel/Filament/Jetstream adapter rather than a neutral foundation core.

Similarly, `liberusoftware/organizations-teams` directly requires Jetstream and calls `Jetstream::useTeamModel()`, `useMembershipModel()` and `useTeamInvitationModel()` in its core service provider. The separately published `organizations-teams-filament` adapter does not remove that Jetstream coupling. A Jetstream adapter boundary or a host-owned model/provider contract is required before claiming framework-neutral organization/team core ownership.

### 13.7 Tenant isolation default is fail-open and needs an explicit security decision

At the pinned Tenancy package ref, `IsTenantModel` adds a global scope only when `TenantContext::currentId()` is truthy. With no context, queries are unscoped. `belongsToTeam(null)` returns true, and `byTeam(null)` applies no filter. The package's `RuntimeContractsTest` explicitly asserts that no-context queries can return records from multiple teams and that a null team is treated as allowed.

This may support central/system operations, but it is a high-risk default for tenant-owned data. The architecture decision must be explicit: tenant-owned models should fail closed when no tenant is established; cross-tenant/system access should require a separate, auditable privileged context or explicit unscoped query API. Add tests for HTTP requests, queued jobs, console commands, Filament central panels, missing/expired tenant context, and cross-tenant authorization. Do not infer data leakage in every consumer without checking its route/middleware/model usage; do treat the current no-context semantics as a critical design risk.

The Tenancy tests directly invoke `SwitchTeam`, while the package's `TenancyServiceProvider` does not itself register that listener. Boilerplate's Admin panel uses Filament's `SyncShieldTenant` middleware, but other hosts/panels must prove their own Spatie team-context wiring.

### 13.8 Adapter/core comparison — first pass

The following adapters have separate package identities and declare dependencies on their underlying core packages where expected:
- Organizations/Teams Filament -> Organizations/Teams + Roles/Permissions.
- Roles/Permissions Filament -> Roles/Permissions.
- Sessions/Devices Filament -> Sessions/Devices.
- Settings Filament -> Settings + Theme Support.
- Localization Livewire -> Localization Core.
- Theme Support Livewire -> Theme Support.

Identity Core Filament is an exception: its manifest and Composer requirements depend on Roles/Permissions but do not declare Identity Core, despite its name and capability label. Its service provider is empty at the pinned ref. Roles/Permissions Filament and Settings Filament also have empty service-provider bodies at this ref; this is not by itself proof that the packages have no behavior, but their actual resources/tests must be checked before they are counted as substantive UI adapters. Organizations/Teams Filament binds a UI-specific `TeamJobNotifier`; Sessions/Devices Filament loads views; Localization and Theme Livewire adapters register Livewire components.

The core/adapter split is therefore partly established in package identities but not consistently reflected in dependency boundaries or actual implementation. Require adapter conformance tests that prove the core remains usable without Filament/Livewire, that adapters depend only on public core contracts, and that panel/plugin registration is controlled by the same module selection state.

### 13.9 Required follow-up work before Phase 0 sign-off

1. Correct Module Manager README/config/manifest default semantics and add a single authoritative rule for default-enabled behavior.
2. Add `module_type` explicitly to all module manifests; classify optional integrations and product capabilities as feature only where safe to toggle.
3. Fix `ModulePlugins` to use the same database activation-resolved inventory as service-provider registration; add cross-panel regression tests.
4. Add Tenancy's provider to `extra.laravel.dont-discover` in Boilerplate and all affected hosts, then require `module:validate --strict` in CI.
5. Separate tenancy core from Filament, Jetstream and Spatie adapters; separate Organizations/Teams domain contracts from Jetstream integration.
6. Decide and implement fail-closed tenant scoping with explicit privileged cross-tenant access.
7. Verify event/listener registration for permission team context in every host and panel.
8. Compare adapter source trees, actual resource/component registrations, and conformance tests across the 19 hosts.
9. Do not mark any of these as fixed until source changes, CI and security tests are executed and linked.


## 14. Fleet-wide tenancy package-discovery audit and shared package lock drift

### 14.1 Tenancy provider discovery status across Composer hosts

The same Composer manifest check was repeated at the pinned refs for all 16 Composer hosts. Fifteen product hosts require `liberusoftware/tenancy`; fourteen of those also require `liberusoftware/module-manager` and `liberusoftware/module-manager-filament`. The `tenancy` package declares `extra.laravel.providers`, so Module Manager hosts must exclude it from Laravel package discovery.

| Host | Module Manager required | Tenancy required | `extra.laravel.dont-discover` contains tenancy |
|---|---:|---:|---:|
| Boilerplate | Yes | Yes | **No** |
| Accounting ERP | Yes | Yes | **No** |
| Automation | Yes | Yes | **No** |
| Banking | No Composer manifest | No Composer manifest | Not applicable |
| Billing | Yes | Yes | Yes |
| Browser Game | Yes | Yes | **No** |
| CMS | No | Yes | **No** (no Module Manager package at this ref) |
| Control Panel | Yes | Yes | **No** |
| CRM | Yes | Yes | **No** |
| Ecommerce | Yes | Yes | Yes |
| Genealogy | Yes | Yes | **No** |
| Healthcare | No Composer manifest | No Composer manifest | Not applicable |
| Liberu Platform | No | No | Not applicable |
| Maintenance | Yes | Yes | **No** |
| Music DAW | Yes | Yes | **No** |
| Music Label | No Composer manifest | No Composer manifest | Not applicable |
| Real Estate | Yes | Yes | **No** |
| SAP | Yes | Yes | Yes |
| Social Network | Yes | Yes | **No** |

At least 11 Module Manager hosts have the Tenancy provider auto-discovery bypass: Boilerplate, Accounting ERP, Automation, Browser Game, Control Panel, CRM, Genealogy, Maintenance, Music DAW, Real Estate and Social Network. Billing, Ecommerce and SAP already exclude the Tenancy package. CMS has no Module Manager dependency at its pinned ref, so it is a separate migration/architecture case rather than counted in those 11.

**Acceptance criterion:** every host using Module Manager must either (a) add the Tenancy package to `extra.laravel.dont-discover` and let Module Manager own provider lifecycle, or (b) document an approved alternative lifecycle. Add `module:validate --strict` to CI for every such host. A package being in `dont-discover` is a prerequisite for reliable module disablement; it is not by itself proof that tenant isolation is safe.

### 14.2 Shared package lock drift

The pinned lockfiles show a broadly consistent foundation package set, with these observed exceptions:

| Package | Observed locked versions | Host(s) with older variant |
|---|---|---|
| `liberusoftware/identity-core-filament` | `1.8.3`, `1.8.4` | `1.8.3`: Accounting ERP, Automation, Billing, Control Panel, CRM, Genealogy, Music DAW, Real Estate. `1.8.4`: Boilerplate, Browser Game, Maintenance, SAP, Social Network. |
| `liberusoftware/organizations-teams` | `1.16.0`, `1.16.1` | `1.16.0`: Browser Game. `1.16.1`: Boilerplate, Accounting ERP, Automation, Billing, Control Panel, CRM, Genealogy, Maintenance, Music DAW, Real Estate, SAP, Social Network. |

The following selected shared packages are consistent across hosts where present: Module Manager `1.10.5`, Module Manager Filament `1.12.3`, Roles/Permissions `1.10.3`, Roles/Permissions Filament `1.8.4`, Tenancy `1.3.3`, Audit `1.12.1`, API Access `1.6.5`, Settings `1.6.1`, Scheduler/Queues `1.7.1`, Notifications `1.5.5` and Webhooks `1.6.1`. Not every host requires every package; absence from a lock is not a failed version check.

The private Liberu Platform host is a separate compatibility outlier at its pinned November 2026 ref: its direct constraints are PHP `^8.5`, Laravel `^13.8`, Filament `^5.0` (no direct Livewire constraint), and its lock resolves Laravel `v13.23.0`, Filament `v5.7.4`, Livewire `v4.3.3`. It should not be silently grouped into the common 13.38/5.11/4.4 product-host baseline.

### 14.3 Dependency governance follow-up

1. Publish a compatibility matrix for each shared core and adapter pair, including minimum/maximum tested Laravel, Filament and Livewire versions.
2. Pin or centrally constrain shared package versions through an approved dependency policy; do not mass-update lockfiles before adapter/core conformance is established.
3. Add a fleet check that compares root Composer requirements, locked versions, source references, `dont-discover` providers and module manifest requirements.
4. Keep product-specific packages out of the foundation package matrix unless they implement a genuinely shared contract.


## 15. Canonical ownership and adapter contracts — 51-module inventory

### 15.1 Boilerplate module taxonomy

At the pinned Boilerplate ref, all 51 tracked modules fall into these declared categories:

| Manifest category | Count | Module names |
|---|---:|---|
| foundation | 27 | `activity-comments`, `api-access`, `application`, `audit`, `currency-context`, `developer-experience`, `feature-flags`, `files-media`, `identity-core`, `import-export`, `integrations`, `jetstream-bridge`, `localization-core`, `notifications`, `observability`, `organizations-teams`, `profiles`, `roles-permissions`, `scheduler-queues`, `search`, `sessions-devices`, `settings`, `tenancy`, `theme-support`, `two-factor-authentication`, `users-roles`, `webhooks` |
| capability | 1 | `analytics-core` |
| adapter | 15 | `analytics-google`, `analytics-meta`, `identity-socialstream`, `integrations-google`, `integrations-imap-pop3`, `integrations-linkedin`, `integrations-mailchimp`, `integrations-meta`, `integrations-microsoft`, `integrations-sso`, `integrations-stripe`, `integrations-twilio`, `integrations-twitter`, `integrations-zernio`, `localization-mymemory` |
| presentation | 8 | `identity-core-filament`, `localization-core-livewire`, `organizations-teams-filament`, `roles-permissions-filament`, `search-api`, `sessions-devices-filament`, `settings-filament`, `theme-support-livewire` |

All 51 module manifests omit `module_type`, so the runtime treats all 51 as infrastructure. Forty-eight declare `default_enabled: true`; three declare false (`analytics-google`, `analytics-meta`, `localization-mymemory`). This confirms that manifest category and runtime switchability are separate dimensions; do not infer feature-toggle eligibility from the category.

### 15.2 Composer-to-manifest conformance

All 51 module Composer manifests were compared to their `module.json`:
- `composer.json.name` is `liberusoftware/{module-name}`.
- `composer.json.type` is `liberu-module`.
- `composer.json.extra.liberu.name` matches the manifest name.
- The Liberu package dependency constraints in Composer match `module.json.requires.packages` after the package-rename canonicalization used by Module Manager.

No mismatches were found in these four metadata checks across the 51 modules. This is static metadata conformance only; it does not prove provider classes load, migrations run, package APIs behave correctly, or tests pass.

### 15.3 Canonical owner/consumer rules for these modules

For each of the 51 packages, the separately published `module-*` repository owns the package source, package version and release. The Boilerplate `modules/{name}` directory is the Composer-installed, tracked checkout at the version pinned in the host lockfile. Boilerplate owns application composition, required/disabled selection, panel configuration, shared host policies and deployment integration; it does not become a second owner of the package's domain logic.

| Capability family | Canonical package owner(s) | Boundary |
|---|---|---|
| Application/module lifecycle | `application`, external `module-manager`, external `module-manager-filament` | Module Manager owns manifests, dependency resolution, activation and diagnostics; the host owns provider bootstrap, panel plugin composition and environment policy. |
| Identity and user base | `identity-core`, `users-roles`, `profiles`, `sessions-devices`, `two-factor-authentication`, `identity-socialstream` | Identity Core owns provider-neutral authentication policy/events; Users/Roles owns the shared Laravel User base, generic user policy and role lookup helper; specialist adapters own Socialstream and UI integrations. |
| Organizations, teams and tenancy | `organizations-teams`, `tenancy` | Organizations/Teams owns teams, membership, invitations and team policy; Tenancy owns tenant context/scoping primitives. Their current Jetstream/Filament/Spatie coupling must be separated as described in §13.6. |
| Authorization | `roles-permissions` | Owns role/permission registry, contextual authorization and policy integration; Filament Shield integration is in `roles-permissions-filament`. |
| Audit and security | `audit`, `api-access`, `webhooks` | Own audit events, API credentials/scopes/idempotency and webhook delivery/security; product domains emit facts through contracts. |
| Operations and integration | `scheduler-queues`, `notifications`, `integrations` plus provider adapters | Own generic scheduling, queue and notification transport, integration connection contracts and provider-specific adapters; domain workflows remain in products. |
| Localization and currency | `localization-core`, `currency-context`, `localization-mymemory` | Own locale/currency context and translation provider adapter; product-specific formatting/business rules remain in product domains. |
| Search, analytics and observability | `search`, `search-api`, `analytics-core`, `analytics-google`, `analytics-meta`, `observability` | Own shared indexing/query contracts, analytics event pipeline and telemetry transport; product-specific entities and analytics meaning stay with product owners. |
| Files and import/export | `files-media`, `import-export` | Own generic file/media lifecycle and transfer tooling; product-specific document meaning and validation stay with product domains. |
| Settings, themes and flags | `settings`, `theme-support`, `theme-support-livewire`, `feature-flags` | Own generic configuration, theme resolution and feature-flag evaluation; product settings schema and entitlements remain with the product/host. |
| Editorial and comments | `activity-comments` | Own generic activity/comment primitives only; CMS editorial workflow and Social Network posts/feeds remain product-owned. |
| External provider adapters | `analytics-google`, `analytics-meta`, `integrations-*`, `localization-mymemory`, `identity-socialstream` | Own provider protocol integration and credential mapping; do not own the business process that invokes the provider. |
| Framework presentation adapters | `*-filament`, `*-livewire` | Own panel pages/resources/widgets/actions/forms/tables and Livewire components; domain invariants and persistence stay in core packages. |

The product-specific module families in Accounting, Billing, CRM, Real Estate, Social Network, Music, etc. remain owned by their respective product bounded contexts. A package's presence in a host dependency list does not transfer domain ownership to Boilerplate.

### 15.4 Adapter implementation evidence

The following adapter implementations were inspected beyond package metadata:
- `identity-core-filament` registers `UserResource`; the resource obtains the user model from Laravel auth config and exposes user/role administration. Its Composer dependency on Roles/Permissions is consistent with the `roles` relationship it uses. It does not directly consume Identity Core classes, so its name/capability should be documented as a user-administration UI adapter rather than implying it implements the authentication core.
- `organizations-teams-filament` registers `TeamResource` and binds the core `TeamJobNotifier` contract to a Filament implementation.
- `roles-permissions-filament` extends Filament Shield's plugin and configures its tenant scoping behavior.
- `settings-filament` registers `ManageSiteSettings` and depends on Settings + Theme Support.
- `sessions-devices-filament` registers the `AccountSecurity` page and loads its views.
- `localization-core-livewire` registers the `language-switcher` Livewire component.
- `theme-support-livewire` registers the `theme-switcher` Livewire component.
- `module-manager-filament` registers the Modules page and enforces the host's `manageModules` Gate for page access and mutation.

Several service provider bodies are intentionally empty because the manifest declares a Filament plugin class and the host's `ModulePlugins` adapter registers that plugin. The plugin/resource classes are the actual UI implementation; an empty provider body alone is not evidence of an empty adapter.

### 15.5 Documentation and naming drift in adapters

- `identity-core-filament` Composer identity and manifest name are `liberusoftware/identity-core-filament` / `identity-core-filament`, but its README still documents `liberusoftware/identity-filament`, `/modules/identity-filament`, and the older repository name. The README also says disabled by default while the manifest says enabled by default.
- `roles-permissions-filament` and `settings-filament` README files say disabled by default while their pinned manifests say `default_enabled: true`.
- `module-manager` and `module-manager-filament` have the same README/manifest default-enabled mismatch noted in §13.3.
- These docs must be generated or validated from the manifest/Composer metadata so installation instructions, package names and default behavior cannot drift independently.

### 15.6 Users/Roles and Roles/Permissions ownership distinction

The package comparison confirms these are related but distinct:
- `users-roles` provides a reusable Laravel User base, `HasUserRoles`, `UserRoleLookup` (team-independent role lookup), and a generic User policy.
- `roles-permissions` owns the permission registry, contextual roles/policies and the `PrivilegedActor` contract. Its provider grants the super-admin bypass only to actors implementing that contract.
- Boilerplate's `App\\Models\\User` extends the Users/Roles base, implements `PrivilegedActor`, and composes Spatie/Jetstream/Filament contracts. This is an explicit host composition, not a second role engine.

Keep the distinction in documentation and package requirements: Users/Roles owns the shared user-model integration; Roles/Permissions owns authorization semantics. Any cross-package contract should be declared as a stable interface rather than inferred from trait names.


## 16. Additional activation and tenant-context security findings

### 16.1 User tenant context is relation-load dependent

At the pinned Tenancy ref, `TenantContext::forUser()` uses `$user->getRelationValue('currentTeam')`. That returns only an already-loaded relation; it does not lazy-load the relationship. Both `SetTenantContext` and `SetPermissionsTeamContext` call this method. The Tenancy tests manually call `setRelation('currentTeam', ...)` before asserting a tenant is resolved, so they do not cover the normal authenticated-user path where Laravel has loaded the user but not its `currentTeam` relation.

Boilerplate's User model does not declare `$with = ['currentTeam']`. Standard auth retrieval therefore does not establish that relation automatically. Unless each host explicitly eager-loads it, API middleware can set a null tenant even when `current_team_id` is populated. Combined with the current no-context unscoped model behavior (§13.7), this creates a high-priority cross-tenant exposure risk in non-Filament requests.

**Required fix/decision:** resolve the current team from a trusted current-team identifier or explicitly load and authorize the relationship. Add tests using a freshly retrieved authenticated user with an unloaded relation, both Sanctum and session guards, no current team, invalid team membership, and request termination. The middleware must fail closed for tenant-owned routes when a tenant is required.

### 16.2 Tenant middleware guard inconsistency

`SetTenantContext` reads only `auth('sanctum')->user()`; `SetPermissionsTeamContext` reads `auth('sanctum')->user() ?? $request->user()`. The two middleware can therefore establish different actor contexts on session-authenticated requests. Standardize actor resolution and ensure tenant context and Spatie permission-team context are set from the same verified actor and team.

### 16.3 Database activation reads fail open on any exception

`ModuleActivations::all()` catches every `Throwable` and returns an empty choices array. The comment explains the missing-table first-install case, but the same behavior also applies to connection errors, permission errors and other query failures. In those cases, previously saved disable choices are silently ignored and manifests' `default_enabled` values take over; a default-enabled module may be loaded despite an operator's stored disable choice.

**Required fix/decision:** distinguish the expected first-migration/missing-table condition from operational database failures. Preserve first-install boot behavior explicitly, but fail closed or stop boot with a clear diagnostic when an existing activation store cannot be read. Add tests for missing table, unreachable DB, permission-denied query, corrupt row and successful persisted choice.

### 16.4 Module activation and panel registration must share one resolved inventory

The finding in §13.4 should be treated as a release blocker for feature-module switching: provider registration reads database activations, but `ModulePlugins::forPanel()` resolves only static config. Extract one application-scoped resolved inventory/selection service and make service-provider loading and every Filament panel consume the same effective selection. Do not duplicate the resolution algorithm in host presentation code.

### 16.5 Permission context and privileged actor composition

Boilerplate's User model explicitly implements `PrivilegedActor` and extends the Users/Roles base model, whose trait provides team-independent role lookup and `isSuperAdmin()`. The Roles/Permissions provider grants a Gate-before bypass only to this interface. This is a valid explicit composition, but all product hosts must prove that their authenticated model implements the contract or deliberately supply an equivalent adapter. The cross-team super-admin bypass must remain explicit, audited and covered by negative tests for ordinary administrators and users with roles in only another team.


## 17. Filament host composition audit across product repositories

### 17.1 Module plugin registration is duplicated across hosts

At the pinned refs, ten hosts contain byte-identical `app/Filament/ModulePlugins.php` (same Git blob SHA `d55e9cc8d4d74547ff67f810d5cffc1d7fdec2d2`):
- Boilerplate
- Accounting ERP
- Automation
- Browser Game
- Control Panel
- Genealogy
- Maintenance
- Music DAW
- SAP
- Social Network

That implementation injects `ModuleRegistry` and calls `resolve(config('modules.enabled'), config('modules.disabled'))`. It does not consume the database activation choices held by `ModuleActivations` / `ModuleInventory`. The same mismatch identified in §13.4 is therefore replicated in ten hosts.

Three further Module Manager hosts use variants with the same static-config problem:
- CRM uses `ModuleRegistry` and static config, then has a `discoverForPanel()` routine that scans every `modules/*/composer.json` and registers discovered Filament resources/pages without filtering against the active module inventory.
- Billing uses `ModuleRegistry` and static config. Its `discoverApplicationComponents()` scans all `modules/billing-*/src/Filament/{Admin|App}/{Resources|Pages|Widgets}` directories without checking the module's runtime activation.
- Real Estate's nested `real-estate-application` package uses `ModuleRegistry` and static config.

Thus **13 of the 14 hosts requiring Module Manager** use a Filament plugin composition path that is not driven by the same database-resolved module inventory as provider boot. The fourteenth, Ecommerce, is a materially better reference implementation.

### 17.2 Ecommerce is the strongest current reference for layered module lifecycle

Ecommerce's `ModulePlugins` injects `ModuleInventory` and enumerates its `booted` manifests, rather than independently resolving the registry from static config. It then adds product-specific definitions implementing `ProvidesPanelPlugins`.

Its `TeamModules` service makes an explicit distinction between:
1. packages installed and booted in the deployment;
2. modules made available by the platform;
3. modules enabled/configured by a team;
4. stores inheriting their team's module state.

It rejects module settings/activation when the team or module is not active and keeps team-level state separate from Composer installation. The service documentation says callers authorize, so all controllers/pages/actions that call it still need authorization review. Its plugin list is deployment-wide; team-level visibility and access to individual module resources must be enforced by the resource/page layer.

Use Ecommerce's `ModuleInventory` consumption and explicit team availability/activation distinction as a design reference, but extract the shared mechanics into the canonical Module Manager Filament adapter rather than copying Ecommerce's product-specific TeamModules implementation into Boilerplate.

### 17.3 Other host composition patterns

- **Billing:** Module Manager is explicitly registered in `bootstrap/providers.php`; panel providers are inside `modules/billing-filament`. The billing aggregator auto-discovers all billing module components, regardless of module activation. It needs to discover only active modules or use module-owned Filament plugin declarations.
- **CRM:** Module Manager is explicitly registered, but the host combines manifest plugins, hard-coded product resources/pages, and package-wide resource/page scanning. This creates a second discovery path that bypasses runtime enablement. Replace scanning with active-inventory-aware discovery or package-owned plugin declarations.
- **Real Estate:** The application/panel composition lives in the `real-estate-application` package rather than root `app/Providers`; its plugin aggregator uses static config. Preserve the product application boundary, but make its plugin list consume ModuleInventory.
- **CMS:** At its pinned ref it does not require Module Manager or Module Manager Filament. It explicitly registers `UsersRolesServiceProvider` and uses a CMS-owned `CmsAdminPlugin`; the host's panel providers manually compose the CMS UI. Treat this as a separate module-lifecycle migration, not as a host already following the shared Module Manager contract.
- **Liberu Platform:** No Module Manager package is required at its pinned older ref; it is also a framework-version outlier (§14.2).
- **Banking, Healthcare and Music Label:** README-only roots at their pinned refs; no host panel/plugin architecture can be audited yet.

### 17.4 Required canonical Filament adapter contract

Move the common panel plugin resolution into `liberusoftware/module-manager-filament` (or a small package with that exact adapter boundary). It must:
- consume the already resolved `ModuleInventory`, not re-resolve `ModuleRegistry` from static config;
- return only plugin classes from booted/active modules for the requested panel;
- reject duplicate plugin IDs and invalid plugin types;
- provide an explicit extension point for product-specific plugin definitions without bypassing deployment activation;
- support active-inventory-aware resource/page/widget discovery, or require packages to register them through a plugin class;
- ensure database activation, configuration overrides, required modules, dependency failures and Laravel package-discovery exclusions produce the same result for provider boot and panel registration.

**Acceptance tests:** default-enabled feature module, default-disabled feature module, database-disabled module, database-enabled module, config-disabled module, required module, missing dependency, provider failure, duplicate plugin ID, and a Filament resource/page belonging to a disabled module. Run against both Admin and App panels. No disabled module may register a provider, plugin, resource, page, widget, route or menu entry unless an explicit documented exception exists.


## 18. Composer autoload and host-overlay audit

### 18.1 Non-standard root autoload mappings

A full pass over the 16 Composer hosts found these non-standard root PSR-4/classmap overlays:

| Host | Root PSR-4 overlays | Root classmap |
|---|---|---|
| Accounting ERP | `Liberu\\AccountingSdk\\ -> sdk/src/`; five `Liberu\\Themes\\*\\` namespaces -> `themes/*/src/` | `modules/organizations-teams/database/factories/` |
| Billing | `App\\ -> modules/billing-application/src/`; `App\\Modules\\ -> modules/billing-extensions/src/`; Database factory/seeder namespaces remapped into billing-application | 40+ module source/factory/seeder paths across billing modules |
| Browser Game | No non-standard PSR-4 overlay | 34 module and host source/factory/seeder paths, including both `modules/*/src` and `modules/*/host/src` |
| CMS | Four `Liberu\\Cms\\*` namespaces mapped to local `modules/cms-*/src/` | None |
| CRM | Five theme namespaces plus `Liberu\\CRM\\UnifiedConversations\\` and `Liberu\\CRM\\AIReceptionAndConversation\\` mapped to local modules | Wildcards `modules/*/src` and `modules/*/database/factories` |
| Other inspected Composer hosts | No non-standard root PSR-4 overlays found | No root classmap found |

This is not automatically wrong: Billing and Browser Game deliberately use a more host-centric/module-tree architecture, while Accounting ERP and CRM include theme and product overlays. However, the root classmaps can overlap package-level PSR-4 autoloaders, and CRM's wildcard can load source from every module whether its runtime provider is active or not. Before consolidation, generate a class-to-file map for each host and detect duplicate FQCNs, overlapping classmap/PSR-4 ownership, stale host folders, and local source that shadows a published package.

### 18.2 Composer repository strategy is not yet uniform

Pinned root Composer manifests declare different counts of custom repositories: Boilerplate 28, Accounting ERP 1, Automation 14, Billing 26, Browser Game 15, CRM 12, Ecommerce 23, Real Estate 18 and SAP 14; CMS, Control Panel, Genealogy, Maintenance, Music DAW and Social Network declare none in the inspected manifest. The private Platform host also declares none.

The lockfile is the reproducible dependency snapshot, but the repository declarations determine where future resolution finds package metadata. The next audit pass must compare each repository URL/package identity against the package source URL recorded in `composer.lock`, identify duplicate or obsolete VCS declarations, and distinguish Packagist releases from direct Git sources. Do not centralize or remove repository declarations until every locked package has a replacement source path.

### 18.3 Required autoload acceptance criteria

1. Every FQCN has one canonical source file and one declared Composer autoload owner.
2. Root host autoload maps only host-owned code, themes, and explicit compatibility shims; it must not broadly classmap package-owned module source without a documented reason.
3. No stale `host/src` or local overlay shadows a separately versioned package.
4. Classmap and PSR-4 discovery must be constrained to the active module inventory where runtime enablement is intended.
5. CI generates and checks the FQCN/file map for duplicate declarations and namespace collisions across the 19 hosts.


## 19. Module Manager UI authorization and test coverage across hosts

### 19.1 Host Gate coverage

The Module Manager Filament page checks for the host-defined `ModuleManagement::ABILITY` Gate. At the pinned refs, the Gate is explicitly defined in 11 of the 14 hosts requiring Module Manager:
- Boilerplate, Accounting ERP, Automation, Billing, Browser Game, Control Panel, CRM, Genealogy, Maintenance, Real Estate and Social Network.

No explicit `ModuleManagement::ABILITY` Gate definition was found in Ecommerce, Music DAW or SAP. The page therefore remains inaccessible under the adapter's fail-closed behavior unless those hosts define the Gate through another supported mechanism. Ecommerce has its separate team-level `TeamModules` feature management; Music DAW and SAP need an explicit decision whether the global Modules page is intentionally unavailable or whether the host Gate is missing.

Gate ownership is host-level and must remain so. The Filament adapter must never invent a universal admin role or silently grant access. Add a host conformance test requiring either an explicit Gate definition with positive/negative authorization tests or a documented “module management UI disabled” declaration.

### 19.2 Existing tests do not cover the newly found panel-inventory mismatch

Boilerplate's `FoundationModulesCoverageTest` exercises `ModuleManagement`, `ModuleActivations`, `ModuleValidator` and `ModuleValidationGuard`; it tests feature-module enable/disable, required/dependency locks, Composer installation checks, and the missing-table fallback. The focused `ModulesPageTest` checks page registration and the host Gate. These tests do not exercise `App\\Filament\\ModulePlugins` against database activation choices, nor prove that disabled modules have no registered resources/pages/widgets/routes.

The Module Manager's current missing-table test asserts that `ModuleActivations::all()` returns an empty array after the table is dropped. It does not distinguish a legitimate first-install missing table from a database outage or query permission failure. Add those negative operational-failure tests before changing the fallback behavior.

### 19.3 Required host conformance matrix

For each of the 14 Module Manager hosts, record:
- module provider lifecycle source (ModuleInventory/ModuleActivations versus static config);
- Filament plugin resolver source;
- resource/page/widget discovery source and whether it filters to active modules;
- Gate definition and positive/negative user authorization;
- Laravel package-discovery exclusions;
- Admin/App/Client panel behavior;
- test proving disabled module UI is absent.

This matrix becomes a release gate for Module Manager / Module Manager Filament package releases.


## 20. Full Liberu lock graph comparison and local path-package reconciliation

### 20.1 Machine-readable inventory

A machine-readable inventory is committed at [`architecture/data/laravel-filament-composer-lock-inventory.csv`](data/laravel-filament-composer-lock-inventory.csv). It covers all 16 pinned Composer hosts and records:
- host and pinned HEAD SHA;
- `composer.json` and `composer.lock` blob SHAs;
- lock content hash;
- production/development scope;
- every locked `liberusoftware/*` package plus Laravel, Filament and Livewire;
- root direct requirement constraint, locked version, source URL/reference and dist URL/reference;
- direct Liberu/framework requirements that were not found in the lock.

The inventory contains 2,662 package rows across the 16 Composer hosts, representing 1,771 distinct Liberu package names. There are 168 Liberu packages shared by at least two hosts. No direct Liberu package requirement was missing from its host lockfile. This targeted inventory excludes unrelated third-party transitive packages; framework package rows are included.

### 20.2 Full shared-package drift supersedes the preliminary sample in §14.2

The full lock comparison finds eight shared Liberu packages with version or source/distribution differences:

| Package | Locked variants | Hosts / significance |
|---|---|---|
| `liberusoftware/application` | `2.1.1` (constraint `^2.0`) vs `1.10.3` (constraint `^1.0`) | Control Panel, CRM and Real Estate remain on v1; the other eleven Module Manager product hosts inspected use v2. This is a major-version compatibility boundary, not merely patch drift. |
| `liberusoftware/identity-core-filament` | `1.8.3` vs `1.8.4` | Accounting ERP, Automation, Billing, Control Panel, CRM, Genealogy, Music DAW and Real Estate use 1.8.3; Boilerplate, Browser Game, Maintenance, SAP and Social Network use 1.8.4. The locked dist refs differ. |
| `liberusoftware/integrations` | `1.15.3` vs `1.8.4` | Genealogy remains on `~1.8.2` / 1.8.4; the other hosts inspected use 1.15.3. This is substantial version/API drift. |
| `liberusoftware/localization-core-livewire` | `1.6.2` vs local path `1.4.1` | Real Estate uses a local path fork, described in §20.4. |
| `liberusoftware/organizations-teams` | `1.16.1` vs local path `1.16.0` | Browser Game uses a local path overlay; core files match the canonical package except Composer/manifest metadata and a host extension directory. |
| `liberusoftware/theme-support` | `1.10.0` vs local path `1.8.4` | Browser Game uses a local path overlay; core files match the canonical package except Composer/manifest metadata and a host extension directory. |
| `liberusoftware/module-billing-invoicing` | Billing `0.1.0` vs SAP `0.2.2` | Dist refs differ; confirm the Billing/SAP product ownership and compatibility contract. |
| `liberusoftware/module-billing-orders` | Billing `0.1.0` vs SAP `0.2.2` | Dist refs differ; confirm the Billing/SAP product ownership and compatibility contract. |

The earlier §14.2 table listed only the first two versions observed in a smaller sample; this full comparison supersedes it. Version drift must be reconciled against release notes and API compatibility before bulk updates.

### 20.3 Local path packages

The 16-host lock inventory contains 30 `path` package rows:
- 27 are Browser Game product-owned modules in its `modules/` tree.
- Two are shared foundation packages in Browser Game: Organizations/Teams and Theme Support.
- One is a shared presentation adapter in Real Estate: Localization Core Livewire.

The 27 Browser Game product modules are appropriately host/product-owned path packages unless a later audit establishes genuinely shared invariants. They should not be extracted into Boilerplate simply because they use the Liberu module manifest format.

### 20.4 Browser Game shared package overlays

Browser Game's local `modules/organizations-teams` and `modules/theme-support` trees were compared recursively with their separately published package repositories:
- All package-owned files match the canonical package source at the inspected ref.
- The local directories add a `host/` subtree and carry older Composer/module manifest metadata.
- Browser Game's root Composer classmap explicitly includes `modules/*/host/src`.

This is a potentially sound host-extension pattern: package-owned code remains canonical while host-specific integration lives in a separate extension directory. Standardize the extension contract and ensure the local manifest version/constraint does not imply a stale package release. Do not merge host-specific files into the shared package core.

### 20.5 Real Estate Localization Core Livewire fork

Real Estate's `modules/localization-core-livewire` path package is not just an older copy. Its recursive tree differs from the canonical `module-localization-core-livewire` package in six paths, including:
- `composer.json` and `module.json`;
- `src/Livewire/LanguageSwitcher.php`;
- the Livewire Blade view;
- its feature test.

The local component accepts an optional locale list, validates it against supported locales, reloads the page after switching, and renders a Filament-specific dropdown. The canonical package uses a simpler Livewire component and redirect/view behavior. The local package also lacks some canonical package tests.

**Decision required:** move generic locale-selection options into the canonical Livewire adapter and create a separate Filament presentation adapter, or explicitly name/version this as a Real Estate-owned adapter that depends on the canonical Localization Core contract. Do not leave an unlabelled fork under the same Composer package name.

### 20.6 Required dependency governance actions

1. Approve a supported version policy for the `application` v1/v2 boundary and migrate Control Panel, CRM and Real Estate only after compatibility review.
2. Update Genealogy's Integrations package after confirming API compatibility and its narrower version constraint.
3. Review the Identity Core Filament 1.8.3/1.8.4 change set and select a supported baseline.
4. Decide whether Billing and SAP intentionally consume different Billing Invoicing/Orders releases; document the cross-product compatibility contract.
5. Standardize Browser Game's host extension contract for Organizations/Teams and Theme Support.
6. Reconcile or re-home Real Estate's Localization Core Livewire fork.
7. Add the CSV inventory generation and drift comparison to CI so new source/ref/version drift is visible before release.


## 21. Integration packages contain undeclared Filament UI and host dependencies

A deeper adapter pass used the pinned Boilerplate source tree and Composer manifests.

### 21.1 Filament resources inside foundation/provider packages

The `integrations` foundation package contains Filament resources under `src/Filament/App/Resources` (OAuth Configuration and Webhook Delivery), but its Composer requirements do not include `filament/filament`, and its module manifest does not declare a Filament presentation plugin/resources entry. Its service provider only registers `IntegrationRegistry` and loads migrations. These resources are therefore not registered by the Boilerplate's manifest-plugin resolver; CRM/Billing's broad directory scanners can discover them through a separate path.

Similarly, `integrations-meta`, `integrations-sso` and `integrations-twilio` contain Filament resource classes under `src/Filament/App/Resources`, but their Composer requirements do not declare Filament and their module manifests do not declare a presentation plugin. They are provider integration packages carrying optional UI code without an explicit UI adapter contract.

### 21.2 Undeclared host trait dependency masked by test stubs

The Meta, SSO and Twilio Filament resources import `App\\Filament\\Concerns\\EnforcesResourcePermissions`. At the pinned Boilerplate ref there is no production file at `app/Filament/Concerns/EnforcesResourcePermissions.php`; the same trait is supplied by `tests/Stubs/HostStubs.php` for tests. This means test loading can succeed with a host-only stub even though the package has no declared reusable dependency that provides the trait.

A package must not depend on an undeclared `App\\` namespace implementation. Move the authorization behavior into a stable shared Filament authorization contract/trait package or a package-owned policy contract. If these resources are retained, split them into `integrations-meta-filament`, `integrations-sso-filament` and `integrations-twilio-filament` packages that explicitly require Filament and the shared authorization adapter.

### 21.3 Adapter boundary actions

1. Move `integrations` Filament resources into an explicit `integrations-filament` adapter or add a manifest-declared optional presentation adapter with a real Composer dependency.
2. Split Meta, SSO and Twilio UI resources from provider-neutral API/model/service packages.
3. Remove all package references to host `App\\` traits unless the host contract is declared and validated; prefer a stable package namespace.
4. Ensure every Filament resource/page/widget is registered through a package-owned Filament plugin or active-inventory-aware manifest entry.
5. Add a non-Filament package test proving provider-neutral integration packages load without Filament installed, and a Filament host test proving adapters register only when active.
6. Add a real host boot test; do not let `tests/Stubs/HostStubs.php` substitute for production services/traits required by shipped package code.

This finding strengthens the recommendation in §17.4: package-wide directory scanning is not a substitute for explicit adapter dependencies and plugin registration.


### 20.7 Path repository configuration confirms intentional host overrides

The path-package rows are backed by explicit root Composer path repositories:
- Browser Game declares `modules/browser-game-*` as a path repository, plus explicit path repositories for `modules/theme-support` and `modules/organizations-teams`. The latter two intentionally override the published shared packages with local host-overlay directories.
- Real Estate declares `modules/localization-core-livewire` as a path repository with `symlink: false`, confirming it packages a local fork rather than consuming the published adapter directly.

This is a valid way to keep product modules local, but shared-package overrides need an explicit ADR, compatibility tests and an exit/migration path. A local path repository with the same Composer package name must never silently become an unreviewed long-lived fork.


## 22. Roles/Permissions configuration and global User resource authorization

### 22.1 Permission catalog reads a config file that is absent from Boilerplate

At the pinned Boilerplate ref:
- `PermissionCatalog` explicitly documents that it builds the catalog from `config/permissions.php` and reads `config('permissions.actions')`, `config('permissions.groups')` and `config('permissions.matrix.*')`.
- `RolePermissionCatalog` reads the same configuration to populate the Filament Role Permission Builder.
- The `roles-permissions` package has no `config/permissions.php`, does not merge a config file in `RolesPermissionsServiceProvider`, and Boilerplate's root `config/` directory has no `permissions.php`.
- The package's own `PermissionCatalogTest`, `RoleConfigurationServiceTest` and `roles-permissions-filament` RoleResource test manually inject `config(['permissions' => ...])` in test setup.

With no production config, `catalogPermissions()` and `RolePermissionCatalog::options()` receive empty groups/actions. The seeder then creates only the hard-coded default permissions and the role builder has no configurable feature permission options. Tests mask this because they always inject the missing config.

**Required fix:** ship a documented package config or a host-owned config file, merge/publish it through the provider, and add a host-level test that boots the actual production config and asserts representative permissions are minted and visible in the role builder.

### 22.2 Identity UserResource is intentionally global but its authorization must be platform-only

`identity-core-filament` explicitly returns false from `UserResource::isScopedToTenant()`, with comments explaining that users can belong to multiple teams and do not have a single `team()` relation. The package and host tests assert that the resource is unscoped and that it can list users from another team. This is a legitimate platform-administration use case only if the resource is restricted to a platform-level privileged actor.

The resource delegates authorization to the `UserPolicy` in `users-roles`, which checks abilities such as `ViewAny:User`. The Roles/Permissions provider has a Gate-before bypass for `PrivilegedActor::isSuperAdmin()`; Boilerplate's User model implements that contract. However, the current UserResource tests use `Gate::before(fn () => true)` and do not prove that a normal team administrator cannot view the global user list. A team-scoped permission accidentally granted for `ViewAny:User` could authorize an unscoped query.

**Required fix/decision:** make the global User resource explicitly platform-super-admin-only, or implement a custom query constrained to the actor's owned/member teams. Add negative tests for ordinary team admins, managers, members and users with permissions in a different team; add positive tests for platform super-admins. Do not rely on the resource's unscoped query plus a generic team-scoped permission name.

### 22.3 Authorization test gaps

- Permission catalog tests manually set the missing config; add a production-config integration test.
- User resource tests bypass Gate with `Gate::before(fn () => true)`; add real policy tests without a global Gate bypass.
- Verify global/system roles (`team_id = null`) and team-scoped roles cannot be confused by the permission context middleware.
- Verify the `PrivilegedActor` bypass is limited to the intended platform role and cannot be obtained by implementing the interface without an audited privileged identity source.


### 22.4 Fleet scope of the missing permission catalog

The lock inventory confirms `liberusoftware/roles-permissions` and `roles-permissions-filament` are installed in 13 Composer hosts. A pinned path check for `config/permissions.php` found it only in CRM; it is absent in the other 12 consumers: Boilerplate, Accounting ERP, Automation, Billing, Browser Game, Control Panel, Genealogy, Maintenance, Music DAW, Real Estate, SAP and Social Network.

This is therefore a shared-package integration requirement missing from twelve hosts, not just a Boilerplate local omission. Either ship/publish a canonical default config from the package or make each host provide a required config with a validation command. The package should fail validation with a clear error rather than silently producing an empty catalog.


### 22.5 Legacy TeamsPermission middleware is fail-open and not wired in Boilerplate

`organizations-teams/src/Http/Middleware/TeamsPermission.php` was inspected. It is not registered in Boilerplate production at the pinned ref, but CRM's `AppPanelProvider` registers it in the App panel's `authMiddleware`. The adjacent `SetPermissionsTeamContext` class is only a thin compatibility subclass of the Tenancy middleware, so Tenancy remains the canonical owner of Spatie team context.

If `TeamsPermission` is ever registered, it has unsafe fail-open branches:
- no current team returns `$next($request)`;
- a route without a matching resource action returns `$next($request)`;
- if the derived permission does not exist, it returns null and allows the request;
- it expects colon-style names such as `view:Contact`, while `PermissionCatalog` mints snake-case names such as `view_contact`.

Its tests manually create colon-style permissions, so they do not prove compatibility with the canonical permission catalog. Retire this middleware or rewrite it to use the shared authorization contract and fail closed for protected routes. Do not treat it as an active production vulnerability in Boilerplate without evidence that a host registers it.


### 22.6 PrivilegedActor host contract coverage

A pinned code-search pass confirms all 13 hosts that install `liberusoftware/roles-permissions` have a host User model implementing `PrivilegedActor` (Boilerplate, Accounting ERP, Automation, Billing, Browser Game, Control Panel, CRM, Genealogy, Maintenance, Music DAW, Real Estate, SAP and Social Network). Ecommerce does not install Roles/Permissions and is not counted.

This is a positive conformance result: the global super-admin Gate-before contract is implemented consistently across current Roles/Permissions consumers. It does not remove the need to test the actual UserResource policy and global query boundary, nor does it repair the missing permission catalog config in twelve of those hosts.


### 16.6 Fleet verification of currentTeam loading and middleware registration

A pinned pass over all 13 User models in hosts that consume Roles/Permissions found:
- each defines a `currentTeam()` relationship backed by `current_team_id`;
- none declares `$with = ['currentTeam']` or another eager-load for that relationship.

A production-code search for the Tenancy middleware shows CRM is the only inspected host explicitly registering both `SetTenantContext` and `SetPermissionsTeamContext` in `bootstrap/app.php`:
- API middleware prepends both before route-model binding;
- web middleware appends `SetPermissionsTeamContext`.

This makes the unloaded-relation defect directly relevant to CRM's API and web context setup. In the other twelve consumers, no equivalent host-level registration was found in the searched source; their Filament tenant middleware may provide panel context, but non-Filament API/queue/console paths need an explicit context proof. Do not assume the middleware is active merely because the package is installed.

The CRM registration order is deliberate (API context before route-model binding), but it does not fix the relation-loading defect. `SetTenantContext` resolves only `auth('sanctum')->user()`; `SetPermissionsTeamContext` falls back to `$request->user()`. Both then call the same relation-load-dependent `TenantContext::forUser()`.


CRM API controllers do contain some independent tenant checks (for example, Contacts adds `byTeam(currentTeamId)` and checks `belongsToTeam()`; WebhookController's `owned()` query scopes to the current team or to the current user's unassigned webhooks). These are mitigating controls for those inspected paths. The route set also exposes Deals, Leads, Tasks, Marketing, Workflows and Webhooks, and the full endpoint/policy matrix has not yet been reviewed. Therefore the finding is a high-priority context-integrity risk with plausible cross-tenant impact, not a runtime-confirmed exploit. The remediation must preserve and test endpoint-level authorization in addition to fixing middleware.


### 16.7 Membership validation and worker cleanup

`TenantContext::forUser()` also trusts the resolved `currentTeam` relationship without verifying that the authenticated user is still a member of that team. The replacement must validate membership (or use a host-provided trusted tenant resolver) before setting context; a stale or tampered `current_team_id` must not grant tenant access.

Positive finding: both `SetTenantContext` and `SetPermissionsTeamContext` implement `terminate()` cleanup. The former clears `TenantContext`; the latter resets Spatie's permission team ID. The `TenantAware` queue middleware also restores/clears job context. Preserve these protections and add tests for exceptions, long-lived workers and consecutive requests/jobs so one tenant can never leak into another request.


### 19.4 Strict module validation is not consistently enforced in CI

A pinned search of all fourteen Module Manager hosts found:
- Ecommerce and SAP invoke `php artisan module:validate --strict` in GitHub Actions workflows.
- Accounting ERP, Automation and Genealogy include `php artisan module:validate` in release/verification scripts, but without `--strict`.
- No equivalent strict invocation was found in Boilerplate, Billing, Browser Game, Control Panel, CRM, Maintenance, Music DAW, Real Estate or Social Network.

`composer validate --strict` is not a substitute; it validates Composer metadata, not the Module Manager provider-discovery/lifecycle contract.

Add the strict command to the canonical CI workflow for every Module Manager host. The command should run after Composer install and before application tests. Its failure must block release.


## 23. Product feature-module example and toggleability policy

The 51 Boilerplate modules are all infrastructure by default, so none is eligible for the Module Manager Filament page's feature-module toggle. In the pinned product-host manifests, the only explicit `module_type: feature` modules found in this pass are Ecommerce's `ecommerce-dropxl` and `ecommerce-printful`:
- both are category `adapter`;
- both declare `default_enabled: false`;
- both depend on the provider-neutral `ecommerce-contracts` package;
- both are described as activated per store.

This is a useful example of separating an optional provider adapter from its provider-neutral contract and from team/store activation. The feature-module manifests are a better toggleability model than marking all adapters as features: infrastructure and required capabilities should remain locked, while optional connectors can be disabled globally and then made available/enabled per tenant.

The full product-module manifest inventory is still required before asserting that no other product host uses `module_type: feature`. Add it to P1-B; do not change the 51 foundation module types or defaults in bulk.


### 21.4 Category labels must describe actual adapter dependencies

Two more category assignments should be reviewed:
- `jetstream-bridge` is currently category `foundation`, but its source registers Fortify actions, password rules and rate limiters and its Composer manifest depends on Laravel Fortify/Jetstream. It is a framework adapter, not a framework-neutral foundation capability; classify it as `adapter` or split its provider integration from neutral identity contracts.
- `search-api` is category `presentation`, but its provider loads HTTP API routes/controllers. Consider `adapter` as the more precise transport boundary.

These category changes do not change runtime behavior by themselves; they make package ownership, dependency rules and future automated validation accurate.


Ecommerce needs a specific resolution: it has two `module_type: feature`, `default_enabled: false` provider adapters and its `TeamModuleOffers` page explicitly says global module on/off is handled by the Modules page. However, no `ModuleManagement::ABILITY` Gate is defined in the pinned host, so the Module Manager page fails closed and is inaccessible. `TeamModuleOffers` only controls whether already-booted definitions are offered to teams; it does not boot a default-disabled Composer module. Define the host Gate and test the global activation path, or explicitly make deployment configuration the only global activation mechanism and update the UI/docs to match.


Ecommerce's authorization layering was also inspected:
- the platform Team Module Offers page checks `StoreAccess::platform(..., 'manage_modules')` and rechecks authorization inside the mutation method;
- the team Integrations page checks `StoreAccess::allows(..., TeamPermission::STORE_MANAGE, $team)` and authorizes again when resolving the team;
- DropXL/Printful import pages require per-store `MANAGE_CATALOGUE` permission and check `ModuleState::isActive()` before using provider credentials or importing products.

This is a good example of platform availability, team activation/configuration and store-level action authorization being separate. Keep the service layer authorization-neutral only if every public entrypoint continues to authorize explicitly.


## 24. Structural inventory of all 51 Boilerplate modules

A recursive tree inventory at the pinned Boilerplate HEAD was not truncated (2,426 tree entries) and confirms:
- 51/51 module directories have `composer.json`, `module.json`, at least one provider class, and at least one PHP test file.
- 50/51 have a README; `tenancy` is the exception.
- 22/51 contain migration files.
- Eleven modules have only one PHP test file: `files-media` and ten provider-specific integration adapters (Google, IMAP/POP3, LinkedIn, Mailchimp, Meta, Microsoft, Stripe, Twilio, Twitter and Zernio). This is a risk-based review signal, not a statement that those tests are insufficient.
- Four modules contain PHP files in a `src/Filament/` directory: `integrations`, `integrations-meta`, `integrations-sso` and `integrations-twilio`. This matches the undeclared UI dependency finding in §21.
- Two modules contain a `src/Livewire/` directory: Localization Core Livewire and Theme Support Livewire.

The machine-readable inventory is [`architecture/data/boilerplate-module-structure-inventory.csv`](data/boilerplate-module-structure-inventory.csv). It records file counts, provider/test/migration footprints and manifest/README presence for every module. The package trees match the separately published source trees at the lockfile refs, so these structural counts apply to both the tracked Boilerplate checkouts and their package sources.

This is a structural inventory only. It does not establish code quality, line coverage, runtime correctness, migration reversibility or API stability; those require package-level review and CI execution.


CRM's permission catalog explicitly mints snake-case names such as `view_contact`, while `TeamsPermission` looks for colon/case names such as `view:Contact`. The middleware therefore does not find the configured catalog permission and falls through to `$next($request)`. CRM's `EnforcesResourcePermissions` trait separately checks the snake-case catalog and composes with parent resource policies, which may protect resources that use it; however, any resource without that trait relies on the ineffective middleware. In addition, the no-current-team branch allows the request through. Treat this as an active authorization conformance defect in CRM's App panel, not as a proven data breach; enumerate every discovered resource and test denied/allowed actions under real team context.

The CRM App panel explicitly calls `discoverForPanel($panel, 'App')`. That scanner loops every `modules/*/composer.json` and discovers `src/Filament/App/Resources` directories without consulting ModuleInventory. It therefore reaches the Meta/SSO/Twilio resources described above even when their module is not active. CRM's source tree contains a separate `Liberu\\CRM\\Core\\Filament\\Concerns\\EnforcesResourcePermissions` trait, but no `App\\Filament\\Concerns\\EnforcesResourcePermissions` implementation; the integration resources import the latter. This creates a concrete class-loading risk when CRM discovers those resources. Confirm with a real App-panel boot test before treating it as a reproduced fatal.


### 21.5 Identity adapter naming/ownership alignment

The provider-neutral `identity-core` package is appropriately independent of Filament and Jetstream. However, `identity-core-filament` does not require `identity-core`; it requires Filament, Livewire and Roles/Permissions, and its primary UI is a User/Role administration surface against the host-configured auth model. Its description also says it is an adapter for the configured identity model.

This may be intentional, but the package name/capability (`foundation.identity.filament`) implies it adapts `identity-core` when it actually adapts the host User model and Roles/Permissions. Decide whether to:
- rename/reclassify it as a User/Role administration adapter (for example, `users-roles-filament` or `identity-admin-filament`), or
- make it consume an explicit identity-core contract and implement genuine identity administration behavior.

Do not add an unnecessary identity-core dependency merely to make the name appear consistent. Keep the provider-neutral `users-roles` base model separate; it has no Jetstream or Filament dependency at the inspected ref.
