# Liberu ecosystem-wide foundation and module unification plan

**Status:** proposed architecture programme and portfolio assessment  
**Applies to:** all Liberu product families, application hosts, technology stacks, shared packages and distributions  
**Architecture authority:** MODULES.md, Boilerplate foundation scope, shared module comparison and product ownership rules  
**Implementation status:** this is a plan, not a claim that packages have been consolidated or all capabilities implemented.

## 1. Executive decision

Adopt one canonical Liberu foundation, a governed catalogue of reusable capability packages, product-owned bounded contexts, and thin application compositions.

> Implement each invariant once at its canonical owner. Reuse it through a versioned contract. Extend it with product policy and adapters rather than copying its implementation.

Keep the existing four-layer model:

1. **Foundation:** domain-neutral application infrastructure from Boilerplate.
2. **Reusable capabilities:** provider-neutral business capabilities with more than one justified consumer.
3. **Product capabilities:** domain-specific records, policies, calculations and workflows.
4. **Applications/distributions:** selected compositions of packages and presentation adapters.

Do not turn Boilerplate into a universal business module. Do not turn every shared noun into a universal entity. A capability is reusable only when its invariants, data ownership, lifecycle and public boundary are genuinely common.

## 2. Portfolio scope and product assessment

The assessment covers all 18 product families in the project index, plus Boilerplate as the foundation.

| Product | Canonical domain ownership | Reuse candidates and boundaries |
|---|---|---|
| **Boilerplate / Foundation** | Application lifecycle, module runtime, identity infrastructure, authorization primitives, tenant context, settings, audit infrastructure, observability and developer tooling. | One source of truth for cross-product infrastructure. It must not own CRM customers, patient records, bank accounts, ERP journals, content, inventory, music rights or product workflows. |
| **Accounting ERP** | General ledger, chart of accounts, journals, posting rules, financial periods, AP/AR accounting, reconciliation, consolidation, financial statements and accounting controls. | Consume Banking settlement/statement contracts, Billing invoice/usage facts, Ecommerce order/return facts, Procurement and Payroll facts. Accounting owns GL postings, not every operational transaction or provider payment flow. |
| **Automation** | Workflow definitions, triggers, rules, execution, orchestration, AI gateway, prompt registry, data processing and automation observability. | Make workflow/rules/approval execution reusable capabilities. Products contribute typed triggers, actions, policy and approval requirements. AI provider routing is shared here, not duplicated inside CMS, CRM, Healthcare or ERP. |
| **Banking** | Regulated-provider-facing account, ledger, transfer, FX, card, credit, crypto, brokerage, treasury, open-banking and financial-crime domains. | Consume platform identity/audit/integration infrastructure and payment/provider contracts where semantics match. Banking's account ledger, holds, settlement and regulated transfer state remain Banking-owned; do not substitute merchant Payment Core for a bank ledger. |
| **Billing** | Commercial catalog for services/plans, subscription lifecycle, usage rating, invoice generation, credits, collections, tax application and recurring quote-to-cash. | Canonical subscription/invoice owner for SaaS, hosting, ISP and recurring service products. Consume Payment Core, Tax contracts, CRM references, Control Panel provisioning and Accounting posting contracts. |
| **Browser Game** | Game worlds, characters, combat, quests, items, game economy, progression, anti-cheat, seasons and live operations. | Consume identity, moderation primitives, notifications, analytics pipeline and media storage. Player accounts are platform identities plus game profiles; virtual currency and game inventory are not Banking money or enterprise stock. |
| **CMS** | Content types, editorial workflow, publishing, sites/channels, content delivery, page composition and CMS-owned information architecture. | Consume files/media, search, localization, workflow/approval, analytics and AI capabilities. CMS editorial publishing is not the same as social posts, CRM campaign execution or Ecommerce product catalogue. |
| **Control Panel** | Infrastructure inventory, provisioning, hosting, DNS, mail, databases, certificates, backups, monitoring, agents and infrastructure operations. | Consume identity, tenant context, secrets/integration infrastructure, audit, workflow, notifications, Billing entitlements and payment status. It owns infrastructure desired state and execution, not commercial invoice or subscription state. |
| **CRM** | Customer relationship context, contact/organization relationship views, lead/deal pipeline, sales/service cases, engagement, customer success and partner operations. | Canonical owner for general commercial relationship management and sales pipeline. Other domains keep their own customer/patient/artist/tenant records and reference CRM when a relationship workflow is needed. Consume CMS, Automation, Billing, Ecommerce and Accounting through contracts. |
| **Ecommerce** | Commerce catalogue, cart, checkout, order, fulfilment, returns, channel, marketplace and commerce inventory/reservations. | Canonical commerce order and fulfilment owner. Consume Payment Core, Tax, Shipping, CMS content, CRM references, Billing subscriptions and Accounting posting contracts. Do not merge service subscription catalogues into physical/digital commerce catalogues. |
| **Genealogy** | Person-in-family-history, relationships, evidence, sources, citations, research conclusions, trees and genetic/family privacy. | Consume foundation identity, files, collaboration, search, import/export and analytics. A genealogy person is not a CRM contact or SAP employee. Living-person and genetic privacy policies remain Genealogy-owned. |
| **Healthcare** | Patient/practitioner registries, clinical encounters, observations, prescribing, consent/legal basis, hospital, pharmacy, laboratory, pharma and clinical interoperability. | Consume platform identity, tenancy primitives, encrypted files, audit transport, notifications and interoperability runtime. Patient registry, clinical consent, clinical signatures and medical records remain Healthcare-owned. Do not use CRM contacts as patient master. |
| **Liberu Platform** | Liberu's own customer-facing platform, product access, marketplace/distribution, account portal, licensing/entitlements and ecosystem operations as defined by its scope. | Compose Boilerplate, Billing, CRM, CMS, Control Panel and Automation. Platform orchestration here means ecosystem/product operations; it must not become a second module manager or a duplicate of the generic Automation workflow engine. |
| **Maintenance** | Asset maintenance lifecycle, work orders, preventative plans, inspections, field service, service inventory, technician dispatch and maintenance compliance. | Consume files, notifications, calendar/resource contracts, procurement, inventory where adopted, CRM relationship references and Accounting cost/posting contracts. Maintenance asset history is not fixed-asset accounting; maintenance work orders are not generic CRM tasks. |
| **Music DAW** | Projects/sessions, audio engine, recording, takes, arrangement, MIDI, instruments, effects, plugin hosting, mixer, automation, musical timing, rendering and performance. | Consume identity/workspaces, storage, media processing jobs, collaboration primitives, notifications and billing entitlements. Keep the real-time audio engine, DAW asset lineage and musical time model local to Music. |
| **Music Label** | Roster, A&R, repertoire, works/recordings, agreements, master/publishing rights, splits, release lifecycle, DDEX, royalties, sync, campaigns and artist portal. | Consume Files Media, CRM, CMS, Ecommerce, Accounting and payment execution contracts. DAW integration is optional, read-only handoff; Label must not duplicate DAW sessions or own GL/payout execution. |
| **Real Estate** | Properties, listings, instructions, valuations, matching, viewings, offers, sales/lettings progression, property management and property-specific parties. | Consume CRM relationship/pipeline capabilities where useful, CMS publishing, media storage, documents/signatures, calendar/booking, Billing, Ecommerce only for relevant commerce and Maintenance for property work orders. Property/tenancy records remain Real Estate-owned. |
| **SAP-style Enterprise Suite** | Enterprise composition, cross-company process orchestration, master-data governance, controlling, intercompany flows, executive read models and enterprise-wide process visibility. | Compose Accounting, Billing, CRM, Procurement, Inventory, Maintenance, Control Panel, HR/Payroll if installed and other domain owners. Do not reimplement their ledgers, customers, orders, projects or workflows. Executive insights should aggregate governed read models, not create duplicate transactional sources. |
| **Social Network** | Social graph, follows/friends, feeds, posts, engagement, communities, messaging, moderation, federation and social discovery. | Consume identity, media storage/processing, notifications, search, moderation/abuse infrastructure and analytics. Social publishing and feed ranking remain Social Network-owned, distinct from CMS editorial publishing. |

### Portfolio conclusions

- **CRM, Billing, Accounting, Ecommerce, Control Panel, Maintenance and Automation** are reusable business capability owners, not merely applications. Other products should integrate with their public contracts instead of recreating their business records.
- **SAP is a composition and governance layer**, not a second implementation of every ERP module.
- **Boilerplate is technical foundation**, not the owner of business capabilities.
- **Banking, Healthcare, Genealogy, Music, Music Label, Browser Game, Real Estate and Social Network** contain strong domain boundaries that must not be flattened into generic people, money, content, scheduling or asset modules.
- The Liberu Platform must compose existing product capabilities. It must not recreate Boilerplate's module manager, Billing's entitlements, CRM's customer lifecycle or Automation's generic workflow runtime.

## 3. Evidence of current duplication and drift

### 3.1 Repeated package source comparison

The current source comparison records 133 repeated Composer package identities across the scanned legacy Laravel application trees:

- 89 identities have matching tracked runtime files and selected runtime metadata.
- 44 identities have runtime or selected metadata differences.
- 70 compatibility symlinks were separately identified; these are alternate paths, not independent copies.

The comparison is pinned to the source inventory commits and dated 25 October 2026. It covers the 14 scanned Laravel Filament applications, not every newer product family or non-PHP technology host. It does not prove behavioral compatibility, test quality or Packagist release availability.

The 44 divergent identities require controlled reconciliation, not blind replacement. Highest-risk examples include:

| Package | Observed variants | Recommended priority |
|---|---:|---|
| Search | 7 | High — indexing, tenant filtering and query behavior |
| API Access | 6 | Critical — scopes, token policy, revocation and rate limiting |
| Audit | 5 | Critical — evidence, migrations, retention and tamper controls |
| Settings | 5 | High — precedence, secrets and cache invalidation |
| Theme Support | 5 | Medium — presentation drift and upgrade compatibility |
| Localization Core | 4 | High — locale/timezone propagation and formatting |
| Module Manager | 4 | Critical — discovery, dependency resolution and enablement |
| Identity Socialstream | 3 | High — identity/session/provider behavior |
| Integrations | 3 | High — credential storage, OAuth and reconciliation |
| Webhooks | 3 | Critical — signing, retries, replay and tenant boundaries |
| Organizations and Teams | 3 | Critical — membership, tenant context and ownership |
| Application | 3 | High — lifecycle and service provider behavior |
| Notifications | 2 | Medium — delivery semantics and preferences |
| Roles and Permissions | 2 | Critical — policy behavior and team scope |
| Scheduler and Queues | 2 | High — idempotency, context restoration and retries |

Other divergent identities include Identity Core, Identity Core API, Identity Core Filament, Sessions/Devices, Currency Context, Import/Export, Analytics Core, and several shared enterprise orchestration packages. Use the machine-readable comparison and package-specific adoption profiles before selecting canonical files.

### 3.2 Cross-project feature-index overlap

A name-only comparison of the feature indexes finds 65 repeated feature slugs. This includes 31 foundation names repeated across 11 older product indexes, plus product-level overlaps. Slug equality is a candidate signal, not proof of duplicated domain behavior.

High-value product-level reviews:

| Repeated feature names | Projects | Recommended treatment |
|---|---|---|
| Business Workflow Reconciliation | Accounting, Billing, Genealogy | Inspect whether this is generic reconciliation orchestration or three distinct reconciliations. Extract common reconciliation contracts/batch primitives only; keep financial, billing and genealogy evidence rules in their owners. |
| Executive Insights | Accounting, Billing, Genealogy | One analytics/read-model platform and shared dashboard primitives; product-specific metric definitions, permissions and drill-downs. |
| Platform Orchestration | Accounting, Billing, Genealogy | Reconcile against Automation workflow runtime and Liberu Platform operations. Avoid multiple generic orchestration engines. |
| Revenue and Care Orchestration | Automation, Billing, Genealogy | Treat as a likely naming/ownership collision. Revenue operations, care processes and genealogy workflows are different; use Automation for generic execution and product-owned triggers/actions. |
| Referrals | CRM, Billing, Ecommerce | Adopt existing Affiliate Contracts/Core as the canonical attribution/commission engine. Product adapters define what constitutes a qualified lead, invoice, subscription or order. |
| Payments, Orders, Catalog, Pricing | Billing, Ecommerce | Share payment execution and price/quote contracts. Keep subscription/service catalog and billing orders distinct from commerce product catalog, cart, checkout and fulfilment. |
| Collections | Accounting, Billing, Browser Game | Do not merge blindly: receivables collection, overdue subscription recovery and in-game collection mechanics are different. Share only generic case/notification primitives. |
| Reporting | Billing, Ecommerce, Maintenance | Share ingestion, reporting infrastructure and access controls; keep metric definitions and source facts product-owned. |
| Personalization | CMS, CRM, Ecommerce | Consider shared audience/segment and decision contracts; CMS content variants, CRM journeys and commerce offers remain separate policy consumers. |
| Collaboration | CRM, Genealogy, Music | Share invitations, membership, comments, notifications and revision primitives only where they match. Genealogy evidence review and DAW revision/position anchors stay domain-specific. |
| Media Library | CMS, Music | Share encrypted object storage, scanning, checksum and processing jobs. CMS content assets and DAW sample/take lineage remain separate catalogues. |
| Publishing | CMS, Social Network | Keep CMS editorial content lifecycle and Social Network posts/feed distribution separate. Share only content representation/media processing where appropriate. |
| Purchase Orders / Procurement | Accounting, Ecommerce, Maintenance, SAP | Define a canonical Procurement capability/contracts after comparing supplier, requisition, purchase order, receipt, invoice matching and inventory semantics. Accounting owns AP posting; Ecommerce owns fulfilment; Maintenance owns parts demand; SAP composes. |
| Scheduling | CRM, Maintenance | Share calendar/timezone/availability contracts; CRM tasks and maintenance dispatch/skills/travel remain distinct. |
| Customer Portal | Accounting, Billing | Share portal shell, identity, delegation, notification and navigation primitives; each product owns its portal data and customer actions. |
| People | Genealogy, SAP | Not duplicates. Genealogy's person and SAP's workforce/employee master are different authorities. |

### 3.3 Limits of the current evidence

The source inventory explicitly records 14 legacy Laravel Filament repositories. Banking, Healthcare, Music DAW, Music Label and some other newer scopes are represented in documentation but are not all present in that source comparison. The next audit must scan all available application hosts and module repositories, including Laravel API, Filament, Inertia, Rust, Go, Next.js, Nuxt, React Native, Flutter and Dart Desktop/Mobile.

Do not claim a code duplication or a successful consolidation solely from matching feature filenames, generated specifications, repository names, symlinks or matching Composer metadata.

## 4. Canonical capability ownership model

### 4.1 Foundation packages

Foundation is domain-neutral infrastructure. It owns platform mechanics, not business meanings.

| Foundation capability | Default policy | Canonical responsibilities | Must not own |
|---|---|---|---|
| Application Core / Runtime | Included in every host | Environment/config validation, app metadata, clocks, IDs, health/readiness, lifecycle hooks | Product settings or workflows |
| Module Manager | Included in every modular host | Manifest discovery, dependency graph, compatibility, enablement, lifecycle, diagnostics and safe disablement | Product feature decisions |
| Settings | Included | Typed configuration, scope/precedence, validation, secret references, cache invalidation and audit | Product-specific configuration schema beyond extension points |
| Observability | Included | Structured logs, metrics, traces, correlation, redaction, health and release metadata | Business analytics |
| Developer Experience | Included in reference boilerplates/tooling; not necessarily runtime | Testbench, factories, quality scripts, architecture checks, CI and upgrade tooling | Product runtime behavior |
| Identity Core | Conditional default when users authenticate | Principal, credentials, authentication, recovery, identity links and security events | Patient, customer, artist, employee, player or contributor master records |
| Sessions and Devices | Conditional with Identity | Sessions, devices, revocation, assurance and risk signals | Product device inventory |
| Two-Factor / Passkeys | Optional packages; security policy decides enforcement | Authentication factors, recovery and step-up | Product approval policy |
| Organizations and Teams | Conditional for multi-user workspaces | Generic organisation/team membership, invitation, switching and membership lifecycle | Provider/site/department, legal entity, label/imprint, property agency or game guild hierarchy |
| Roles and Permissions | Conditional when privileged/shared access exists | Permission registry and policy evaluation primitives | Product's complete authorization model |
| Tenancy | Conditional for multi-tenant hosts | Tenant resolution, isolation primitives, context propagation, tenant-aware jobs/cache/search | Product tenant hierarchy or data ownership |
| Audit | Default for business products; security audit hooks in all hosts | Append-only actor/context/action evidence, integrity, retention hooks and export infrastructure | Clinical record provenance, financial ledger or rights evidence as the domain source of truth |
| Localization Core | Included for user-facing products | Locale, timezone, translation, formatting, negotiation and fallback | Clinical terminology, legal jurisdiction rules or product catalogues |
| Currency / Money Types | Conditional where money exists | Money value object, currency metadata, exact arithmetic, formatting and FX-rate contract | FX dealing, payment ledger, accounting GL, game currency |
| Notifications | Conditional default for operational user-facing products | Channel abstraction, templates, preferences, delivery, retries, inbox primitives | Product trigger semantics, clinical urgency or financial alert decisions |
| Scheduler and Queues | Conditional default for async products | Job execution, retries, locks, scheduling, failure handling and context restoration | Product appointments, tours, DAW transport or maintenance dispatch |
| Files and Media Storage | Optional capability; enable when files exist | Storage abstraction, upload, scanning, checksums, access grants, transformations and retention hooks | Clinical document classification, DAW asset lineage, CMS content model |
| Search Infrastructure | Optional | Index lifecycle, authorized query primitives, adapters, reindex and pagination | Product relevance/ranking or clinical search policy |
| API Access | Optional | Service principals, tokens, scopes, rate limits, versioning and revocation | Product API business resources |
| Webhooks / Event Delivery | Optional | Signed endpoint delivery, retries, replay controls, receipts and observability | Product event meaning or provider-specific webhook verification |
| Integrations Runtime | Optional | Provider connection registry, OAuth flow, credential references, health and sync orchestration | Provider business logic or domain mapping |
| Import / Export | Optional | File jobs, schema validation, mapping framework, dry-run, progress and error reports | GEDCOM, FHIR, ISO 20022, DDEX, accounting or commerce semantics |
| Feature Flags | Optional | Typed, scoped rollout and lifecycle | Product entitlement/billing authority |
| Activity / Comments | Optional reusable capability | Generic activity timeline, mentions, subscriptions and internal comments | Clinical notes, legal evidence, financial audit or social feed |
| Analytics Event Core | Optional | Consent-aware event envelope, routing, deduplication, redaction and delivery | Product KPI definitions, clinical outcome metrics, royalty calculations |
| Theme / Presentation Support | Host-specific | Tokens, layout regions, theme extension and accessible defaults | Domain logic or forced UI dependencies |

### 4.2 Default package profiles

Avoid making every package a dependency of every product. Provide explicit metapackage profiles:

- **foundation-core:** Application Core, Module Manager, Settings, Observability and shared runtime contracts. Required by modular hosts.
- **foundation-web:** foundation-core plus Identity, Sessions/Devices and baseline access security for authenticated web applications.
- **foundation-business:** foundation-web plus Audit, Organizations/Teams, Roles/Permissions and Tenancy when multi-tenant.
- **foundation-operations:** queues/scheduler, notifications, webhooks and integrations where the host performs asynchronous operational work.
- **foundation-content:** Files/Media, Search, Import/Export and localization extensions for content-heavy applications.
- **foundation-api:** API Access, API conventions, idempotency, rate limiting and service identities for API hosts.
- **foundation-analytics:** Analytics Core and consent-aware event delivery.
- **foundation-native:** technology-specific secure storage, device/session integration, offline cache/sync primitives and telemetry adapters for mobile/desktop hosts.

These are dependency profiles, not one huge package. A metapackage must contain no domain implementation. Products can override a profile with a documented reason, and optional features remain independently disableable.

### 4.3 Reusable capability packages outside Foundation

These packages contain business behavior or provider-neutral orchestration. They may be used by multiple products, but should not be installed in every application.

| Capability family | Canonical owner / recommendation | Consumers and boundary |
|---|---|---|
| Merchant payments | Existing Payment Contracts + Payment Core + provider adapters | Billing and Ecommerce; selected CRM/ERP flows. Banking account transfers and ledger remain separate. |
| Affiliate/referrals | Existing Affiliate Contracts + Affiliate Core | CRM, Billing, Ecommerce and potentially other products through source-specific conversion adapters. |
| Subscription/invoicing | Billing | Liberu SaaS, Control Panel, CRM offers, platform subscriptions and recurring services consume Billing. |
| General ledger/accounting | Accounting | All operational products emit posting requests/source references; Accounting owns GL. |
| CRM relationship/sales | CRM | Products integrate when they need commercial contact lifecycle, sales pipeline or customer success. Do not force patient/artist/player/person master records into CRM. |
| Workflow/rules/approvals | Automation | Shared execution engine and approval contracts; products own triggers, actions, domain approval policies and safety constraints. |
| AI gateway | Automation | Shared provider routing, model catalog, policy, cost/usage, structured outputs and evaluation; domain-specific AI behavior remains in products. |
| Tax calculation | New Tax Contracts/Core candidate | Billing/Ecommerce and other taxable products. Jurisdictional rules/provider adapters; Accounting owns tax postings/returns and products own tax context. |
| Procurement | New Procurement Contracts/Core candidate after domain comparison | Maintenance and SAP first; Accounting/Ecommerce may consume purchasing and supplier contracts. Keep AP accounting in Accounting and fulfilment in Ecommerce. |
| Inventory/stock | Shared contracts first; core only after schema/invariant review | Ecommerce, Maintenance and SAP. Keep game inventory, DAW sample catalogues and clinical/pharmacy stock domain-specific unless a genuinely common physical-stock model is proven. |
| Media processing | Shared Media Processing Core candidate | CMS, Music, Music Label, Social Network, Real Estate and Healthcare document processing. Generic transformations/jobs only; DAW DSP/audio engine and DICOM/PACS remain specialist. |
| Document workflow/signature | Shared document lifecycle/signature contracts candidate | Agreements, approvals, evidence and document review. Clinical signature/provenance, banking evidence and label rights retain distinct domain semantics. |
| Collaboration primitives | Existing Activity/Comments plus contracts; extract revision core only if justified | CRM, Genealogy, DAW, Label. Domain-specific conflict models and evidence anchors remain owned by each product. |
| Calendar/resource availability | Shared calendar/availability contracts candidate | CRM, Maintenance, Real Estate, Healthcare and Label. Booking, dispatch, care appointments and release schedules retain separate policies. |
| Reporting/BI | Analytics Core + reusable query/report infrastructure | Executive dashboards can share presentation/query primitives; product-owned metric definitions and governed read models remain canonical. |

Do not extract a package merely because three product documents use the same word. Require at least two real consumers, a stable domain model, a canonical owner and a conformance test suite.

## 5. Contracts and extension architecture

### 5.1 Package layering

```text
Product Application / Distribution
  ├── Product composition and product-specific policy
  ├── Product domain modules
  ├── Optional presentation adapters
  └── Optional integration/provider adapters
           |
Reusable Capability Core
  ├── Provider-neutral business behavior
  ├── Canonical persistence and invariants
  └── Versioned domain events
           |
Capability Contracts
  ├── Interfaces and immutable DTOs
  ├── Commands, queries and event schemas
  └── Errors, identifiers and capability descriptors
           |
Boilerplate Foundation
  ├── Runtime / Module Manager / Identity primitives
  ├── Tenancy / Authorization / Audit infrastructure
  ├── Settings / Jobs / Notifications / Files
  └── Observability / Integration delivery
```

Dependencies point downwards. Foundation never depends on products. A capability core never depends on a consuming product. Presentation and provider adapters depend on the contracts/core they implement or expose.

### 5.2 Contract rules

Every cross-package integration must define:

- Stable package and capability identity, semantic version and supported compatibility range.
- Commands for authorized state changes and queries for read models.
- Immutable request/response DTOs with typed money, dates, identifiers and tenant context.
- Versioned domain events with event ID, event type/version, occurrence time, producer, tenant context, correlation/causation IDs and schema reference.
- Idempotency, duplicate delivery, ordering and replay behavior.
- Authorization requirements and the authoritative owner of the decision.
- Failure semantics, retries, timeout/uncertain outcomes and reconciliation.
- Deprecation policy and migration path.
- Contract tests and examples for every supported technology.

PHP consumers use PHP interfaces/DTOs; HTTP consumers use OpenAPI 3.1 and RFC 9457 Problem Details; asynchronous consumers use a versioned event schema and delivery contract. Rust, Go, Dart, React, Vue, Next.js, Nuxt, React Native and Flutter clients consume generated or verified client types from the canonical schemas. Generated types do not replace server-side authorization or domain validation.

Do not share Eloquent models, internal tables, ORM relations, vendor SDK objects or framework-specific service classes across package boundaries. Cross-product writes occur only through the owning command/API. Read models may be projected locally with source and version provenance.

### 5.3 Product extension pattern

A reusable capability exposes extension points such as:

- Provider adapter registry.
- Product-specific policy interface.
- Domain event listener/consumer.
- Command validator or eligibility policy.
- Read-model projector.
- Presentation adapter.
- Import/export mapper.
- Feature/entitlement descriptor.

Example: Payment Core owns merchant payment intent and capture state. Ecommerce supplies order amount, tax/discount snapshot and fulfilment reference; Billing supplies invoice/subscription context. Each product consumes the same normalized payment contract but owns its own order/invoice lifecycle. Banking transfers use a distinct banking payment/settlement contract and Banking ledger.

### 5.4 Module lifecycle and optionality

The module manifest must distinguish:

- required: required for this host/profile to operate.
- recommended: recommended but host can operate without it.
- optional: independently installable and disableable.
- capability: provided interface or service.
- requires: hard dependency.
- uses: optional integration.
- conflicts: incompatible implementations/providers.
- replaces: explicitly compatible implementation substitution.
- degraded_mode: documented behavior when optional provider/module is absent.

Composer installation is not runtime enablement; runtime enablement is not user authorization; authorization is not commercial entitlement.

Disabling a module must stop routes, listeners, jobs, UI registrations and scheduled tasks safely. It must not silently delete data. Dependants must be disabled, migrated to an alternative provider, or operate in a declared degraded mode. Required core capabilities cannot be disabled in a way that makes the host unsafe or corrupts domain state.

## 6. Consolidation programme

### Phase 0 — Governance and complete inventory

1. Freeze new copies of any package already owned by Boilerplate or a shared capability owner.
2. Refresh the source inventory across every available product and host repository, including PHP API/Filament/Inertia, Rust, Go, Next.js, Nuxt, React Native, Flutter and Dart.
3. Inventory Composer, Go, Cargo, npm and pub manifests; package identities; symlinks; migrations; providers; routes; UI registrations; tests; consumers; and release tags.
4. Generate a capability registry mapping every module to one canonical owner, package identity, category, supported contracts, consumers and implementation status.
5. Review all 44 currently divergent repeated identities with pinned package-specific adoption profiles; refresh this number after the expanded scan.
6. Assign an accountable owner and architecture decision record (ADR) to every cross-product capability.

**Exit criteria:** no package identity has ambiguous ownership; every product module is classified as foundation, shared capability, product capability, presentation, adapter or distribution.

### Phase 1 — Stabilize critical foundation

Consolidate in risk order:

1. Module Manager and application lifecycle.
2. Identity Core, sessions/devices, MFA/passkeys and identity presentation adapters.
3. Tenant context, Organizations/Teams and Roles/Permissions.
4. Audit infrastructure.
5. API Access and Webhooks.
6. Integrations and credential/secrets references.
7. Settings and configuration precedence.
8. Scheduler/Queues and Notifications.
9. Localization, Currency Context and Search.
10. Files/Media, Import/Export, Feature Flags, Analytics Core and Theme Support.

For every package: select canonical owner, compare runtime files and migrations, define contract, write upgrade/data migration, publish a compatible release, migrate one pilot consumer, test, then roll out to remaining consumers. Never overwrite divergent migrations without a reviewed data-preserving plan.

**Exit criteria:** each critical foundation identity has one canonical source/release stream; consuming applications pin supported versions; drift detection prevents re-copying.

### Phase 2 — Unify existing shared business capabilities

Prioritize capabilities already documented with multiple consumers:

1. Payment Contracts/Core and gateway adapters; remove billing-specific gateway duplication only after parity and migration checks.
2. Affiliate Contracts/Core; migrate CRM, Billing and Ecommerce referrals through source adapters.
3. Subscription/invoicing under Billing; remove local subscription/invoice engines where they duplicate Billing's authority.
4. General ledger under Accounting; operational products emit posting contracts.
5. Workflow/rules/approval execution under Automation; reconcile duplicate platform orchestration and executive workflow packages.
6. Analytics/read-model/reporting infrastructure; retain product-owned metrics.
7. Activity/comments and collaboration primitives.
8. Shared import/export, document/file and integration infrastructure.

**Exit criteria:** at least two real consumers use each shared core through a published contract and conformance tests; no product writes the shared owner's tables.

### Phase 3 — Build missing shared contracts where evidence justifies them

Run focused design spikes for:

- Tax Contracts/Core and regional adapters.
- Procurement Contracts/Core.
- Inventory/Stock Contracts and optional core.
- Media Processing Core.
- Document Lifecycle/Signature Contracts.
- Calendar/Resource Availability Contracts.
- Shared audience/segmentation/decision contracts for personalization.

Each spike must compare the actual domain invariants and source implementations. If the common model cannot be stated without a large collection of product-specific conditionals, keep separate cores and publish only the narrow integration contract.

**Exit criteria:** an approved ADR, at least two committed consumers, canonical schema/contract, ownership, tests and migration plan before a package is created.

### Phase 4 — Product adoption in controlled waves

| Wave | Pilot consumers | Capabilities to adopt |
|---|---|---|
| A | Billing, Ecommerce, CRM | Payment Core, Affiliate Core, Notifications, Webhooks, Audit, Identity |
| B | Accounting, SAP, Maintenance | Accounting posting contracts, Procurement/Inventory contracts, workflow and reporting |
| C | CMS, Social Network, Real Estate | Files/Media, Search, localization, publishing boundaries, media processing |
| D | Healthcare, Banking | Foundation security, audit, tenancy, integrations, files, event delivery; retain regulated/clinical domain models |
| E | Genealogy, Browser Game, Music, Music Label, Liberu Platform | Identity, media, collaboration, workflow, analytics and platform service contracts as appropriate |

The sequence is based on reuse and risk, not a requirement to delay product-specific development. Healthcare and Banking can adopt hardened foundation infrastructure early while keeping their high-risk domain capabilities isolated.

### Phase 5 — Extend contracts across technology hosts

1. Treat PHP packages as one implementation of the canonical capability contracts, not as the universal source of every language's internals.
2. Publish OpenAPI 3.1 and event schemas from the canonical contract repositories.
3. Generate/verify Rust, Go, Dart, TypeScript, React Native and Flutter clients.
4. For independently implemented Rust/Go services, run the same contract and domain conformance suites against the same golden test vectors.
5. Keep database ownership and migrations with the service/module that owns the aggregate; do not create multiple writers for one database table.
6. Keep frontend presentation and device behavior native to each host while reusing schema-derived DTOs, validation rules where safe, design tokens and behavioral tests.

**Exit criteria:** every supported host can consume the same versioned capability contract and passes its conformance suite; unsupported implementations are clearly marked.

### Phase 6 — Enforce and continuously measure

Add CI checks for:

- Duplicate package identity with multiple source owners.
- Duplicate runtime files outside approved generated/vendor snapshots.
- Package dependency cycles and forbidden product-to-product dependencies.
- Foundation imports of product namespaces.
- Product-local reimplementation of canonical foundation services.
- Direct cross-module table writes.
- Missing contracts for cross-product integrations.
- Missing tenant context and authorization tests.
- Module disable/enable, migration and recovery tests.
- API/event schema compatibility and deprecation.
- Supported PHP/Laravel/Filament/Livewire, Rust, Go, Dart and frontend compatibility matrices.

Publish a dashboard with canonical owners, consumers, versions, implementation state, source commit, test evidence, drift, deprecated packages and migration status.

**Exit criteria:** drift is detected before merge, every shared package has an owner and consumer matrix, and all supported applications use declared dependency versions rather than copied source.

## 7. Recommended first canonical ownership decisions

Approve these as portfolio rules before changing code:

1. Boilerplate owns technical foundation; it does not own business entities.
2. Automation owns generic workflow execution, rules and approval orchestration; product-specific actions and policies stay in their domains.
3. Billing owns commercial subscription and invoice lifecycles.
4. Payment Core owns merchant payment execution; Banking owns regulated account/transfer/ledger behavior.
5. Accounting owns the enterprise general ledger and financial statements.
6. CRM owns general customer relationship and sales lifecycle; other products keep domain-specific person/party records.
7. Ecommerce owns commerce catalogue, cart, order, fulfilment and returns.
8. Control Panel owns infrastructure provisioning and runtime state; Billing owns commercial service subscriptions and entitlements.
9. Maintenance owns maintenance work orders and asset service history; Accounting owns financial fixed-asset accounting.
10. CMS owns editorial content lifecycle; Social Network owns social posts, feeds and graph.
11. Genealogy owns family-history people and relationships; Healthcare owns patient/practitioner records; Music Label owns artist/rights-holder relationships.
12. Music DAW owns production sessions and musical assets; Music Label consumes optional approved master handoff.
13. SAP composes domain owners; it must not fork them.
14. Shared providers, regional adapters and technology implementations remain independently versioned and replaceable.

## 8. Definition of done for unification

The programme is complete only when:

- Every capability has one documented canonical owner.
- Every repeated package identity is either one canonical release or an approved compatibility fork with a sunset plan.
- Product integrations use public versioned contracts.
- Product-owned data and invariants remain with the product domain.
- No application copies shared runtime code to obtain a capability.
- Foundation profiles are small, composable and safe to omit when not required.
- Optional module disablement is tested and does not silently destroy data.
- Rust, Go, Dart and frontend implementations pass the same contract suites where they implement the same capability.
- All product applications can upgrade shared packages independently within declared compatibility ranges.
- Implementation claims are backed by repository, commit, tests and CI evidence.

## 9. Related documentation

- Canonical module architecture: MODULES.md
- Boilerplate foundation catalogue: ../projects/boilerplate/BOILERPLATE.md
- Shared module comparison: SHARED-MODULE-COMPARISON.md
- Source inventory: SOURCE-INVENTORY.md
- Shared module adoption and consolidation guide: SHARED-MODULES.md
- Unified Payments: PAYMENTS.md
- Affiliate and Referral Contracts: AFFILIATES.md
- API architecture: API.md
- Tenancy: TENANCY.md
- Security: SECURITY.md
- Product repository matrix: ../projects/REPOSITORIES.md


## 10. Phase 0 execution tracker

The audit programme is tracked as a Wayfinder map in [documentation issue #32](https://github.com/liberusoftware/documentation/issues/32). It contains the work packages, accountable roles, repository scope, explicit blockers, execution steps and acceptance criteria.

| Issue | Work package | Primary accountable role |
|---|---|---|
| [#33](https://github.com/liberusoftware/documentation/issues/33) | Governance, repository inventory and audit register | Programme Architecture Lead |
| [#34](https://github.com/liberusoftware/documentation/issues/34) | Laravel/PHP package and runtime duplication baseline | PHP Foundation Maintainer |
| [#35](https://github.com/liberusoftware/documentation/issues/35) | Laravel Filament, Livewire and Boilerplate host audit | Laravel Application/Foundation Maintainer |
| [#36](https://github.com/liberusoftware/documentation/issues/36) | Laravel API and Inertia React/Vue host audit | API Architecture Maintainer |
| [#37](https://github.com/liberusoftware/documentation/issues/37) | Next.js, Nuxt and React Native host audit | TypeScript/JavaScript Platform Maintainer |
| [#38](https://github.com/liberusoftware/documentation/issues/38) | Flutter and Dart desktop/mobile host audit | Dart/Flutter Platform Maintainer |
| [#39](https://github.com/liberusoftware/documentation/issues/39) | Rust and Go host/module readiness audit | Systems Languages Maintainer |
| [#40](https://github.com/liberusoftware/documentation/issues/40) | Shared module identity, ownership and release-contract audit | Module Platform Maintainer |
| [#41](https://github.com/liberusoftware/documentation/issues/41) | Cross-product capability ownership and dependency decisions | Enterprise Domain Architecture Lead |
| [#42](https://github.com/liberusoftware/documentation/issues/42) | Security, tenancy, module lifecycle and migration-risk audit | Application Security/Platform Reliability Lead |
| [#43](https://github.com/liberusoftware/documentation/issues/43) | Consolidated Phase 0 findings, ADRs and Phase 1 backlog | Programme Architecture Lead |

The work packages use GitHub task-list references and explicit `Part of` / `Blocked by` relationships as the documented fallback where native sub-issue/dependency operations are unavailable. No package migration or runtime consolidation is authorized by these audit issues. Phase 1 begins only through separately approved implementation issues after the #43 completion gate is met.
