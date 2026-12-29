# Laravel PHP / Filament Phase 0 Findings and Implementation Backlog

**Audit date:** 2026-12-29  
**Scope:** Laravel PHP, Filament 5 and Livewire 4 application hosts in the Liberu Software ecosystem  
**Status:** Evidence baseline published; Phase 0 is not signed off; Phase 1 implementation remains blocked pending review and approval.

## 1. Executive summary

The pinned source audit establishes a credible shared-package architecture, but the runtime and tenant-isolation contracts are not yet consistent across hosts.

The strongest positive result is that all 51 tracked module directories in Boilerplate are exact checkouts of their separately published Composer package trees at the refs recorded in Boilerplate's lockfile. Their Composer package identities, installer metadata and Liberu dependency maps also match their module manifests. This is a sound foundation for a package-owned source model with Boilerplate acting as the composition host.

The highest-risk findings are:

1. Tenant context can resolve to null when the authenticated user's `currentTeam` relationship is not already loaded. Tenant-owned model scopes currently fail open when no context exists.
2. The module activation repository catches every Throwable and returns no activation choices. A database outage can therefore discard persisted disable choices and fall back to manifest defaults.
3. Eleven Module Manager hosts require the Tenancy package but do not exclude its auto-discovered provider from Laravel package discovery.
4. Thirteen of fourteen Module Manager hosts resolve Filament plugins from static config rather than the database-resolved ModuleInventory. CRM and Billing additionally discover UI components from all module directories without checking activation.
5. Tenancy and Organizations/Teams packages contain direct Filament/Jetstream/Spatie integrations that weaken the intended core/adapter boundaries.

No source-code consolidation or remediation was performed. No Composer install, application boot, migration, static-analysis command or test suite was executed in this audit.

## 2. Scope and evidence method

The 19 pinned Laravel PHP Filament repositories are listed with exact HEAD SHAs in [the detailed unification audit](LARAVEL-FILAMENT-FOUNDATION-UNIFICATION.md), section 12.

- 19/19 repository HEAD refs pinned.
- 16/19 hosts have `composer.json` and `composer.lock` at their pinned refs.
- Banking, Healthcare and Music Label are README-only roots at the pinned refs and have no Composer manifest or lockfile.
- Liberu Platform is private, inspected through the authorized connection, and materially older than the common product-host framework baseline.
- All 51 Boilerplate module directories were compared with their package source repositories at the exact lockfile source refs.
- All 51 module Composer identities, installer metadata and Liberu dependency maps were compared with `module.json`.
- Composer requirements, lock package counts, selected shared package versions, root autoload overlays, custom repository counts, Module Manager integration, Filament plugin composition and tenancy/authentication source were inspected.

The evidence is static and pinned to the recorded refs. File presence, manifests and tests in a repository are not evidence that the application boots or that tests pass.

## 3. Current audit completion

| Workstream | Evidence status | Remaining work |
|---|---|---|
| Repository inventory | Initial pass complete: 19/19 pinned | Re-pin immediately before any later implementation work |
| Composer baseline | Targeted Liberu package graph complete for 16/16 hosts (2,662 rows); 3/19 are README-only | Third-party transitive dependency/security diff remains |
| Boilerplate module audit | 51/51 package trees and metadata compared | Inspect runtime behavior, migrations, tests and package API contracts in depth |
| Shared capability ownership | Initial ownership matrix published | Obtain product/domain owner approval and resolve disputed boundaries |
| Filament/Livewire adapters | Initial adapter and host-composition audit | Complete conformance matrix across every host and panel |
| Module lifecycle / tenancy / authorization | High-risk static findings recorded | Runtime reproduction, security tests and host-by-host remediation plan |
| Phase 0 report/backlog | This report and detailed evidence register published | Review, owner sign-off and focused implementation issues |
| Runtime/CI verification | Not executed | Run only in controlled CI/disposable environments after review |

## 4. Key findings and severity

| ID | Severity | Finding | Canonical owner |
|---|---|---|---|
| F-01 | Critical security risk pending runtime verification | `TenantContext::forUser()` uses `getRelationValue('currentTeam')`, which does not load an unloaded relationship. Tenant middleware can therefore set null context for a freshly retrieved user. | Tenancy package |
| F-02 | Critical security design risk | `IsTenantModel` is unscoped without tenant context; `belongsToTeam(null)` returns true. Package tests explicitly assert these semantics. | Tenancy package + product hosts |
| F-03 | High | `ModuleActivations::all()` catches every Throwable and returns an empty selection. Operational database failures can ignore saved disable choices. | Module Manager |
| F-04 | High | Eleven Module Manager hosts require Tenancy but omit it from `extra.laravel.dont-discover`, allowing Laravel package discovery to register its provider outside Module Manager lifecycle. | Each affected host |
| F-05 | High | Thirteen of fourteen Module Manager hosts use static config for Filament plugin resolution rather than database-resolved ModuleInventory. | Module Manager Filament + hosts |
| F-06 | High | CRM and Billing discover resources/pages/widgets by scanning module directories without filtering against active inventory. | CRM/Billing hosts + Module Manager Filament |
| F-07 | High | Tenancy directly depends on Filament, Jetstream and Spatie Permission; Organizations/Teams directly calls Jetstream model registration. | Tenancy + Organizations/Teams |
| F-08 | Medium | All 51 Boilerplate manifests omit `module_type`; all default to infrastructure. Forty-eight default enabled, three disabled. The Module Manager UI only switches feature modules. | Shared module maintainers |
| F-09 | Medium | Three of fourteen Module Manager hosts have no explicit Module Manager Gate definition found: Ecommerce, Music DAW and SAP. The page fails closed and is inaccessible unless another supported Gate registration exists. | Each host |
| F-10 | Medium | Composer autoload overlays vary significantly. Billing, Browser Game and CRM use broad classmaps; CRM scans all module source paths. Namespace overlap is not yet proven, but must be checked. | Host maintainers |
| F-11 | Medium | Shared lock versions drift: identity-core-filament 1.8.3/1.8.4 and organizations-teams 1.16.0/1.16.1. | Package release owners |
| F-12 | Medium | Several README files have stale package names or default-enabled statements that contradict Composer/module manifests. | Package maintainers |
| F-13 | Medium | CMS does not use Module Manager at its pinned ref; Liberu Platform is an older framework baseline; Banking, Healthcare and Music Label are not Composer applications at their pinned refs. | Product owners |\n| F-14 | High | Integration packages contain Filament resources without declaring Filament; CRM's App panel auto-discovers them from every module, and Meta/SSO/Twilio import a missing App trait, creating a class-loading risk masked by Boilerplate test stubs. | Integrations + Module Manager Filament |\n| F-15 | High | Roles/Permissions is used in 13 hosts but only CRM has the required permissions catalog config. The global UserResource is unscoped and tests bypass Gate; require platform-only authorization. | Roles/Permissions + host owners |\n| F-16 | Medium | Only Ecommerce and SAP run strict Module Manager validation in CI; 3 hosts run non-strict scripts and 9 have no invocation found. | Module Manager + host owners |

### Fleet-wide provider-discovery exception

Eleven hosts require Tenancy and Module Manager but do not exclude the Tenancy provider: Boilerplate, Accounting ERP, Automation, Browser Game, Control Panel, CRM, Genealogy, Maintenance, Music DAW, Real Estate and Social Network. Billing, Ecommerce and SAP already exclude it. CMS requires Tenancy but does not require Module Manager at its pinned ref, so it is a separate lifecycle case.

### Strong positive findings

- All 51 Boilerplate module directories match their separately published package trees at the exact lockfile source refs.
- All 51 Composer package names, `liberu-module` types, `extra.liberu.name` values and Liberu dependency maps match their module manifests.
- The common product-host stack is PHP ^8.5, Laravel ^13.38, Filament ^5.11 and Livewire ^4.4.8; sampled locks resolve Laravel 13.48.0, Filament 5.12.6 and Livewire 4.4.13.
- The Module Manager already has useful dependency resolution, cycle detection, required-module protection, manifest validation, fail-fast provider registration and a Gate-protected Filament page.
- Ecommerce is a useful reference for separating deployment-installed modules from platform availability and team-level activation.

## 5. Canonical ownership decisions proposed

| Capability | Canonical owner | Consumer/adapter boundary |
|---|---|---|
| Module manifests, discovery, dependency resolution, activation store, validation | `module-manager` | Hosts compose configuration and provider bootstrap |
| Module administration page and Filament panel plugin resolution | `module-manager-filament` | Host defines Gate; package owns Filament integration |
| Authentication/identity contracts | `identity-core` | Socialstream and UI integrations remain adapters |
| Shared User base model, generic User policy and team-independent role lookup | `users-roles` | Host User model composes product-specific traits/contracts |
| Roles, permissions and privileged-actor contract | `roles-permissions` | Filament Shield integration remains in `roles-permissions-filament` |
| Organizations, teams, membership and invitations | `organizations-teams` | Jetstream and Filament integrations must be adapters |
| Tenant identity/context and tenant-owned scoping | `tenancy` | Filament tenant resolution, Jetstream team model and Spatie permission context must be adapters |
| Search, analytics, notifications, audit, files/media, import/export, webhooks, scheduler/queues | Respective shared capability package | Product domains own business meaning and workflows |
| Provider integrations | Each provider adapter package | Core capability owns provider-neutral contract |
| Product entities, invariants, persistence and workflows | Product bounded-context repositories | Shared packages expose contracts; they do not own product data |

The 51 tracked `modules/{name}` directories are Composer-installed, tracked package checkouts at the lockfile-pinned package version. The package repository owns the source and release; Boilerplate owns composition and deployment configuration.

## 6. Sequenced implementation backlog

These are proposed work packages. Create focused implementation issues in canonical owner repositories only after the owners approve the contracts and migration approach.

### P0-A — Make tenant context fail closed

**Owner:** Tenancy package maintainers  
**Consumers:** All hosts using Tenancy  
**Dependencies:** Product/security owner decision on central cross-tenant operations

**Acceptance criteria**
- Resolve current team for a freshly retrieved authenticated user even when the relationship is not preloaded.
- Use one verified actor-resolution path for Sanctum and session guards.
- Tenant-owned model queries fail closed when no tenant is established.
- Cross-tenant/system access requires a separate explicit privileged context or audited bypass API.
- Add HTTP, API, Filament, queue, console, missing-tenant, invalid-membership, Octane/RoadRunner and cross-team negative tests.
- Preserve and document a safe central administration path without making ordinary no-context queries global.

### P0-B — Make activation-store failures safe

**Owner:** Module Manager maintainers  
**Dependencies:** P0-A not required

**Acceptance criteria**
- Distinguish first-install missing-table behavior from connection, permission and query failures.
- Do not silently discard persisted disabled choices on operational failure.
- Emit actionable diagnostics and fail closed where an existing activation store is unavailable.
- Test missing table, unreachable database, denied query, corrupt activation row and valid persisted choices.

### P0-C — Restore Module Manager ownership of provider lifecycle

**Owner:** Module Manager maintainers + affected host maintainers  
**Affected hosts:** Eleven listed under F-04

**Acceptance criteria**
- Add Tenancy to each affected host's `extra.laravel.dont-discover`.
- Confirm no Module Manager-owned provider remains in Laravel package discovery.
- Run `module:validate --strict` in CI for each host.
- Prove disabling Tenancy prevents its provider, migrations, routes, listeners and bindings from registering.
- Document CMS separately because it does not use Module Manager at this ref.

### P1-A — Publish one canonical Filament module-plugin resolver

**Owner:** Module Manager Filament maintainers  
**Consumers:** Fourteen Module Manager hosts

**Acceptance criteria**
- Resolver consumes ModuleInventory and the effective database activation state.
- Provider boot and Admin/App/Client panel registration use the same resolved inventory.
- Disabled modules cannot register plugins, resources, pages, widgets, routes or navigation.
- Replace static-config copies in thirteen hosts.
- Replace CRM/Billing package-wide resource scans with active-inventory-aware discovery or package-owned plugin declarations.
- Include Ecommerce's product-specific extension contract without moving TeamModules into the foundation package.
- Test default-enabled, default-disabled, DB-enabled, DB-disabled, config-disabled, required, missing dependency, duplicate plugin ID and disabled UI component cases.

### P1-B — Define module type and default-enabled policy

**Owner:** Module Manager maintainers + package owners

**Acceptance criteria**
- Every module manifest explicitly declares `module_type`.
- Every module has an approved rationale for default enabled/disabled.
- Distinguish infrastructure, feature, adapter, presentation and product categories from switchability.
- Only modules with a proven disable/enable lifecycle are marked feature.
- Test that infrastructure modules cannot be toggled in the UI and feature modules can be toggled safely.
- Document the current 51 Boilerplate module classification before changing any defaults.

### P1-C — Separate foundation contracts from framework adapters

**Owners:** Tenancy, Organizations/Teams, Module Manager Filament, affected adapter maintainers

**Acceptance criteria**
- Tenancy core no longer directly requires Filament, Jetstream or Spatie Permission, or is explicitly reclassified as a framework integration package with a new neutral core.
- Organizations/Teams domain contracts/models do not call Jetstream static registration APIs directly.
- Jetstream, Filament and Spatie integrations have separate packages/contracts and compatibility tests.
- `jetstream-bridge` is categorized as an adapter rather than a neutral foundation capability.
- `search-api` category is reviewed as an HTTP adapter/presentation boundary.
- Core packages boot and pass tests without optional presentation adapters installed.

### P1-D — Standardize host authorization for Module Manager

**Owner:** Each product host owner; Module Manager Filament provides the contract

**Acceptance criteria**
- Each of the fourteen hosts either defines `ModuleManagement::ABILITY` with positive/negative authorization tests or explicitly disables the global Modules page.
- No implicit universal admin role is introduced.
- Gate semantics are consistent with panel access, platform administration and privileged-actor contracts.
- Ecommerce's TeamModules actions are separately checked for authorization at every entrypoint.

### P1-E — Complete Composer/autoload governance

**Owner:** Foundation/package release maintainers + host maintainers

**Acceptance criteria**
- Produce a full package-name/constraint/locked-version/source-URL/source-ref diff for all 16 Composer hosts.
- Explain and approve identity-core-filament and organizations-teams lock drift.
- Reconcile custom VCS repository declarations with lockfile sources.
- Generate FQCN-to-file maps and detect duplicate classes, overlapping PSR-4/classmap mappings, stale host folders and package shadowing.
- Keep root host autoload maps limited to host-owned code and documented compatibility shims.
- Add Composer validation and dependency consistency checks to CI.

### P2-A — Generate package documentation from manifests

**Owner:** Shared package maintainers + documentation maintainers

**Acceptance criteria**
- Package name, install path, default-enabled status, module type, dependencies and capabilities in README match Composer/module manifests.
- Fix the stale `identity-core-filament` README package name.
- Resolve default-enabled documentation mismatches in Module Manager, Module Manager Filament, Identity Core Filament, Roles/Permissions Filament and Settings Filament.
- Add a CI documentation drift check.

### P2-B — Decide host readiness and migration paths

**Owner:** Product owners + architecture lead

**Acceptance criteria**
- Banking, Healthcare and Music Label each have an explicit decision: provision as Laravel/Filament hosts, keep as specification-only repos, or archive/replace.
- CMS has an approved Module Manager adoption or exception plan.
- Liberu Platform has a framework/dependency alignment plan or a documented reason to remain on its older baseline.
- Real Estate and Billing nested application-module layouts remain product-owned but conform to the canonical panel plugin resolver.

## 7. Phase 0 exit gate

Do not begin Phase 1 consolidation until all of the following are true:

- [ ] All Phase 0 workstream issues #33–#42 have evidence and owner review; the non-PHP technology audits remain open.
- [ ] The Composer source/ref and dependency graph diff is complete for all 16 Composer hosts.
- [ ] All 51 Boilerplate module source trees and package/manifest metadata checks are retained as reproducible evidence.
- [ ] Product owners approve the capability ownership matrix and specialist domain boundaries.
- [ ] The 14-host Module Manager lifecycle/Gate/panel conformance matrix is complete.
- [ ] Tenant-context and activation-store risks have approved ADRs and reproducible test cases.
- [ ] Critical/high findings have canonical owner issues, dependencies, rollback and measurable acceptance criteria.
- [ ] Foundation, Module Platform, technology host and affected product owners explicitly sign off; dissent and residual risks are recorded.
- [ ] No Phase 1 source consolidation is inferred from this audit report.

**Current decision:** Phase 0 remains open. This report is the Laravel PHP / Filament slice of the evidence, not an overall ecosystem sign-off.


## 8. Completed targeted Liberu lock graph comparison

The machine-readable inventory is committed at [`architecture/data/laravel-filament-composer-lock-inventory.csv`](data/laravel-filament-composer-lock-inventory.csv). It covers all 16 Composer hosts, including pinned HEAD, Composer/lock blob SHAs, lock content hash, production/development scope, every locked Liberu package, Laravel/Filament/Livewire versions, direct constraints and source/dist references.

The inventory contains 2,662 rows, 1,771 distinct Liberu package names and 168 packages shared by at least two hosts. No direct Liberu requirement was missing from its host lockfile.

The full comparison expands the initial version-drift list to eight packages:
- `application`: v1.10.3 in Control Panel, CRM and Real Estate versus v2.1.1 in eleven other product hosts.
- `identity-core-filament`: v1.8.3 versus v1.8.4.
- `integrations`: Genealogy remains on v1.8.4 while other hosts use v1.15.3.
- `localization-core-livewire`: Real Estate uses a divergent local path fork at v1.4.1.
- `organizations-teams` and `theme-support`: Browser Game uses local path overlays at older manifest versions; package-owned files match canonical source except for metadata and a separate host extension subtree.
- `module-billing-invoicing` and `module-billing-orders`: Billing uses v0.1.0 while SAP uses v0.2.2 with different source refs.

The inventory also found 30 local path-package rows: 27 product-owned Browser Game modules, two shared Browser Game package overlays, and the Real Estate Localization Livewire fork. The full evidence and proposed reconciliation are in §20 of the detailed architecture audit.

### Updated backlog additions

- **P1-E1 — Resolve `application` v1/v2 compatibility:** owner: Application package + Control Panel/CRM/Real Estate owners. Acceptance: document API breakpoints, migrate consumers or preserve v1 support, add compatibility tests and align constraints.
- **P1-E2 — Reconcile Integrations and Identity Filament drift:** owner: respective package maintainers + Genealogy/older-host owners. Acceptance: changelog review, version matrix, API compatibility tests and approved baseline.
- **P1-E3 — Resolve Billing module release split:** owner: Billing and SAP product owners. Acceptance: approve shared domain ownership, release compatibility contract and tests for both v0.1/v0.2 consumers.
- **P1-E4 — Standardize Browser Game host overlays:** owner: Browser Game + Organizations/Teams + Theme Support maintainers. Acceptance: host extension contract, no duplicated core code, explicit compatibility/version metadata.
- **P1-E5 — Re-home Real Estate localization fork:** owner: Real Estate + Localization package maintainers. Acceptance: generic behavior moved to canonical adapter or explicitly owned Filament adapter; remove same-name local fork; tests cover optional locale list and Filament UI.

This completes the targeted Liberu package lock comparison, not the full third-party dependency audit. Non-Liberu transitive dependency security/version review remains outside this CSV and must be handled by each host's dependency/CI process.


## 9. Additional adapter-boundary finding

The integration packages need a further split/conformance pass. The `integrations` foundation package contains Filament resources but does not require Filament or declare a Filament presentation entry in its module manifest. Meta, SSO and Twilio integration packages also contain Filament resources without declaring Filament as a Composer dependency. Those three resource families import `App\\Filament\\Concerns\\EnforcesResourcePermissions`, which is not present in Boilerplate's production app tree at the pinned ref; a test-only `HostStubs.php` file supplies the trait.

This is a hidden host dependency and a likely source of host-specific resource discovery failures. Move these resources into explicit Filament adapter packages, require the correct Filament version, and depend on a shared authorization contract rather than an undeclared `App\\` class.

**Backlog addition — P1-F: split integration UI adapters**
- **Owner:** Integrations package maintainer + Module Manager Filament maintainer.
- **Dependencies:** shared authorization adapter contract and canonical plugin registry (P1-A).
- **Acceptance:** provider-neutral integrations packages load without Filament installed; separate Filament adapters declare Filament dependencies, register resources through package plugin manifests, use no undeclared host `App\\` traits, and pass real host boot/authorization tests. Test stubs must not be the only provider of a required production class.


The path-package review also confirmed explicit Composer path repositories: Browser Game overrides Organizations/Teams and Theme Support from local directories alongside its product-owned `modules/browser-game-*` packages; Real Estate overrides Localization Core Livewire from a local path with `symlink: false`. Treat the former as host extensions requiring a documented contract and the latter as a fork requiring reconciliation, not as ordinary package version drift.


## 10. Additional authorization/configuration findings

Two further host-level issues were found in Boilerplate:

1. The Roles/Permissions catalog reads `config/permissions.php`, but that file is absent from Boilerplate's tracked config tree and the package provider does not merge/publish one. Its tests manually inject the config, masking the production gap. Without it, the permission catalog and Filament role builder receive empty groups/actions.
2. Identity Core Filament deliberately leaves UserResource unscoped to a tenant so platform administrators can manage users across teams. The tests assert global visibility but use a global Gate bypass; they do not prove that an ordinary team administrator cannot see the same global user list. The policy uses generic `ViewAny:User` permission checks, so this must be explicitly platform-only or use a custom query scoped to the actor's teams.

**Backlog addition — P1-G: close permission catalog and global UserResource authorization gaps**
- **Owner:** Roles/Permissions + Users/Roles + Identity Core Filament maintainers.
- **Dependencies:** explicit platform-vs-team role policy decision.
- **Acceptance:** ship/publish a real permission catalog config and test production boot without test-time config injection; restrict global UserResource to platform super-admins or scope its query to owned/member teams; test negative cases for team admins, managers, members and users with permissions in another team. Remove global Gate bypasses from authorization tests.


The permission catalog gap is fleet-wide: Roles/Permissions and its Filament adapter are locked in 13 Composer hosts, but only CRM has `config/permissions.php`. The other twelve consumers are Boilerplate, Accounting ERP, Automation, Billing, Browser Game, Control Panel, Genealogy, Maintenance, Music DAW, Real Estate, SAP and Social Network. Resolve this in the package contract or require a validated host config in every consumer.


A legacy `TeamsPermission` middleware in Organizations/Teams is not registered in Boilerplate production at the pinned ref, but its implementation is fail-open when there is no current team or when the expected permission is absent. It also expects colon-style permission names while the canonical PermissionCatalog mints underscore-style names. Retire it or rewrite it around the canonical authorization contract before any host wires it into routes.


A positive authorization conformance check: all 13 hosts that install Roles/Permissions implement its `PrivilegedActor` contract on their host User model. Ecommerce does not install that package and is not counted. This validates the host super-admin Gate contract at the static source level, but does not replace real policy tests for the globally unscoped UserResource.


A pinned pass across all 13 Roles/Permissions host User models found that each defines `currentTeam()` but none eager-loads it. CRM is the only inspected host that explicitly registers Tenancy's `SetTenantContext` and `SetPermissionsTeamContext` in `bootstrap/app.php`; those middleware call the relation-load-dependent resolver. The defect is therefore directly relevant to CRM's API and web context setup. Other hosts need a separate proof that non-Filament requests/jobs/commands establish tenant context; package installation alone does not wire the middleware.


Tenant resolution must also verify that the authenticated actor is still a member of the resolved team; do not trust a stale/tampered `current_team_id`. Preserve the existing positive behavior where middleware terminators clear TenantContext and Spatie's permission team ID, and retain the queue middleware's restore/clear behavior. Add consecutive-request/job tests to prevent context leakage in long-lived workers.


CI validation coverage is also uneven: only Ecommerce and SAP run `php artisan module:validate --strict` in GitHub Actions. Accounting ERP, Automation and Genealogy run the command without `--strict` in verification scripts. No strict invocation was found for the other nine Module Manager hosts. `composer validate --strict` does not replace this lifecycle check.

**Backlog addition — P1-H: enforce strict module validation in CI**
- **Owner:** Module Manager maintainers + all fourteen host owners.
- **Dependencies:** P0-C provider-discovery exclusions.
- **Acceptance:** every Module Manager host runs `php artisan module:validate --strict` after Composer install and before tests/release; the command verifies provider discovery and module manifest constraints; failure blocks merge/release.


The pinned product-module search also found two real feature-module examples in Ecommerce: `ecommerce-dropxl` and `ecommerce-printful`. Both are optional provider adapters, `module_type: feature`, `default_enabled: false`, and depend on provider-neutral `ecommerce-contracts`. This is a useful global-package/tenant-availability pattern. The complete product-module manifest inventory remains part of P1-B; do not assume these are the only feature modules until that inventory is complete.


Ecommerce requires a specific Gate decision: it has two default-disabled feature adapters and its Team Module Offers page says global activation is handled by the Modules page, but no Module Manager Gate is defined. Team Module Offers only changes availability for already booted modules; it cannot boot a default-disabled package. Define the Module Manager Gate and test global activation, or document deployment config as the only global activation mechanism.


## 11. Structural inventory of all 51 Boilerplate modules

A recursive source-tree inventory (2,426 entries, not truncated) confirms every one of the 51 modules has Composer metadata, a module manifest, at least one provider class and at least one PHP test file. Fifty have a README; Tenancy does not. Twenty-two contain migrations. Eleven modules have only one PHP test file (Files/Media and ten provider-specific integration adapters). Four modules contain Filament resources under `src/Filament` despite missing declared Filament dependencies/presentation entries, reinforcing the adapter-boundary finding.

The machine-readable structural inventory is [`architecture/data/boilerplate-module-structure-inventory.csv`](data/boilerplate-module-structure-inventory.csv). This is a structural footprint, not a quality or test-coverage verdict; package behavior, migration reversibility and public API compatibility still require code review and CI.


The legacy `TeamsPermission` middleware is not registered in Boilerplate, but CRM's AppPanelProvider does register it in the App panel. CRM's `config/permissions.php` uses snake-case names such as `view_contact`; the middleware looks for colon/case names such as `view:Contact` and allows the request when the permission record is absent. CRM's separate resource trait checks snake-case permissions, which may protect resources that use it, but any discovered resource without that trait relies on an ineffective middleware. The no-current-team branch also allows the request. Treat this as an active authorization conformance defect requiring resource-by-resource tests, not a runtime-confirmed data breach.


CRM's App panel calls a scanner that discovers `src/Filament/App/Resources` in every module directory without filtering against ModuleInventory. It reaches Meta/SSO/Twilio resources that import a missing `App\\Filament\\Concerns\\EnforcesResourcePermissions` trait; CRM has a differently namespaced trait. This is a concrete class-loading risk requiring a real App-panel boot test, not yet a reproduced fatal.


The Identity adapter boundary also needs a naming/ownership decision: `identity-core-filament` does not depend on `identity-core`; it depends on Filament/Livewire and Roles/Permissions and exposes a configured-host User/Role administration surface. Either rename/reclassify it as a User/Role administration adapter or make it consume a genuine identity-core contract. Do not add a meaningless dependency solely to match the package name.
