# Liberu Music — Music Label Management & Artist Empowerment Platform

**Product owner:** Liberu Software  
**Initial customer:** Microphone Kennel Productions  
**Product model:** Open-source-first, modular, independently deployable application  
**Status:** Discovery and technical blueprint — no production implementation authorised by this document  
**Target stack:** PHP 8.5+, Laravel 13, Filament 5, Livewire 4, SQL, Redis, Sanctum and Composer modules

## 1. Product direction

Liberu Music is a standalone Liberu Software product for independent record labels, music collectives, artist-management businesses and music-production companies. Microphone Kennel Productions is the first customer and reference configuration, not the application itself.

Product principle:

> Technology should empower record labels. Record labels should empower artists. Artists should empower one another.

The platform must support one-label dedicated deployments and multi-label shared deployments, while keeping label data, access, agreements, catalogue, rights, releases, financials and community spaces strictly isolated.

## 2. Architecture decisions

1. Use the canonical Liberu Composer module architecture, module manager, manifest validation, package installer, explicit module enablement and separate presentation adapters.
2. Domain packages must not depend on Filament. Provide optional Filament, Livewire, API and portal adapters.
3. Reuse existing Liberu capabilities only through supported public contracts, actions, queries, events or documented integration boundaries. Do not couple to another module's private models or tables.
4. Keep music-specific concepts in music-owned modules. Do not fork shared CRM, accounting, media, identity or ecommerce foundations.
5. Distinguish installation, enablement, authorisation, tenant availability and commercial entitlement.
6. Enforce tenant context fail-closed for sensitive operations. Do not rely solely on an Eloquent global scope that becomes unrestricted when context is missing.
7. Make royalty calculations reproducible from immutable source transactions, contract terms, split snapshots, exchange rates, deductions and calculation version.
8. Do not represent draft or pending rights metadata as verified legal ownership. Preserve evidence, source and effective dates.
9. External distribution is provider-neutral. Manual delivery is a first-class workflow. Never assume a distributor exposes an API.
10. Artist subscriptions are not required. Label licensing is independent from artist royalty entitlements.

## 3. Initial Liberu reuse candidates

These are candidates for source-level integration assessment, not an assertion that every documented capability is complete.

| Capability | Candidate | Integration direction |
|---|---|---|
| Application host | project-boilerplate-laravel-php-filament | Compose product and panel configuration |
| Module runtime | module-module-manager | Required infrastructure |
| Composer placement | composer-installer | Install tracked module packages |
| Identity / teams / roles | foundation identity, organizations-teams, roles-permissions | Reuse |
| Tenancy | module-tenancy | Reuse after fail-closed security review |
| CRM relationships | module-crm-core | Extend via contracts |
| Contracts | module-crm-contracts | Extend for music-specific schedules and rights clauses |
| Documents | module-crm-documents | Reuse for agreements and controlled document versions |
| Files and media | files-media | Reuse storage, scanning and access contracts |
| Campaigns | module-crm-campaigns | Reuse/extend marketing campaign workflows |
| Community | module-crm-communities | Reuse/extend artist spaces and moderation |
| Collaboration | module-crm-collaboration | Reuse for work handoffs and collaboration |
| Learning | module-crm-learning-and-courses | Reuse for artist education |
| Accounting | module-accounting-erp and accounting capability packages | Integrate approved financial postings |
| Ecommerce | Ecommerce capability packages | Integrate merchandise catalogues and orders |
| Analytics, audit, notifications, webhooks, import/export | Foundation packages | Reuse where contracts meet needs |

For each candidate, maintain evidence for source implementation, tests, package version, public API, tenancy behaviour, licence and compatibility. A feature specification or README alone does not prove implementation parity.

## 4. Product domains and proposed package boundaries

Package names below are proposals; reserve them only after reviewing the current Liberu repository inventory and naming rules.

### 4.1 Label and roster

- Label profile, trading identity, brand assets, contacts, legal and tax configuration.
- Label staff, departments, invitations, roles and delegated authority.
- Label configuration, locale, currency, time zone, release policies and approval thresholds.
- Artist recruitment pipeline, application forms, screening, waiting list, onboarding and offboarding.
- Artist legal identity stored separately from public stage identity.
- Artist teams, representatives, managers and business contacts where lawful and necessary.
- Configurable roster capacity, contracts-in-force count, reserved places and waiting-list policy.
- Initial Microphone Kennel setting: maximum 10 signed artists. This must be configuration, never a global constraint.

### 4.2 Artist profile and relationship

- Artist profiles, stage names, biography, images, social links, genres, contact preferences and public visibility.
- Private identity and contact details, consent, verification state and authorised access.
- Artist status, milestones, goals, activity history and relationship timeline.
- Artist portal with profile, agreements, releases, tasks, statements, learning and community.

### 4.3 Agreements, rights and compliance

- Agreement templates, parties, terms, clauses, schedules, versioning, approvals, signature provider adapter, notices, renewals, termination and audit.
- Recording, distribution, producer, collaboration, publishing, licence and release-specific agreements.
- Rights interests for composition, lyrics, master recording, artwork, samples, territories, formats, uses and time windows.
- Rights holders, legal basis, ownership/share percentage, exclusivity, restrictions, source evidence, effective dates and disputes.
- Capture original master ownership as the default business principle for Microphone Kennel unless a signed agreement expressly says otherwise.
- Rights conflict detection, unresolved claims, takedown requests and evidence retention.
- Digital signing must use a verified provider or an auditable manual execution workflow. Never claim an electronic signature is legally sufficient without jurisdiction-specific review.

### 4.4 Music catalogue and repertoire

- Works/compositions, recordings, tracks, versions, releases, release editions and track lists.
- Singles, EPs, albums, compilations, remixes, instrumentals, clean/explicit versions and alternate masters.
- ISRC, UPC/EAN and other identifiers with validation and provenance. Do not fabricate identifiers.
- Songwriters, composers, lyricists, producers, performers, featured artists, engineers, publishers and other credits.
- Metadata, languages, genres, territories, parental advisory, durations, technical characteristics and artwork.
- Split sheets, ownership evidence, contributor acknowledgements and metadata approval.
- Duplicate detection and controlled corrections with history.

### 4.5 Media and production

- Secure master, stems, rough mixes, mixes, masters, previews, instrumental/acapella and deliverable assets.
- File checksums, audio metadata, format validation, malware scanning, retention and access policy.
- Recording projects, producers, studios, sessions, tasks, revisions, mixing/mastering workflow and feedback.
- Private review links, expiring access, downloads, annotation/time-coded feedback and approvals.
- Keep media bytes in Files & Media or an approved object-storage adapter; music modules own the domain metadata and workflow.

### 4.6 Release planning and distribution

- Release lifecycle, release calendar, metadata readiness, asset checklist, approvals, territory/date windows, versioning, takedowns and corrections.
- Delivery package manifests, DSP-specific metadata mapping, validation reports and delivery evidence.
- Provider-neutral adapter contract, provider capability discovery, credentials isolation, idempotency, retry/backoff, status polling/webhooks and reconciliation.
- Manual distributor submission and outcome capture must work without API credentials.
- Store delivery snapshots and provider responses for audit. Never imply delivery or live publication until confirmed.

### 4.7 Royalty accounting

- Contractual split agreements by revenue stream, work, recording, release, territory, period and effective date.
- Gross receipts, source reports, currency, FX evidence, commissions, distributor fees, taxes/withholding, recoupable costs and permitted deductions.
- Revenue allocation, contract waterfall rules, recoupment balances, minimum thresholds, reserves, adjustments, reversals and disputes.
- Statement periods, draft/review/approved/issued states, artist statements and payment status.
- Calculation engine must use decimal-safe monetary values, deterministic rounding policy and immutable calculation inputs/results.
- Imported statements must be idempotent and reconcilable to source rows. Duplicate imports cannot create duplicate liabilities.
- Royalty ledger is music-domain subledger; approved postings integrate into Accounting ERP. ERP general ledger remains authoritative for accounting.
- Do not automatically net voluntary 1p contributions against royalties.

### 4.8 Artist development and empowerment

- Individual development plans, measurable goals, review periods and progress evidence.
- Courses, lessons, resource libraries, assessments, certificates and learning paths.
- Mentoring, coaching, workshops, recording opportunities, performance slots and promotional opportunities.
- Opportunity applications, selection criteria, decisions and feedback.
- Artist-controlled visibility and consent for development information.

### 4.9 Community and collaboration

- Label community spaces, artist groups, discussions, comments, events, moderation and member settings.
- Artist collaboration calls, requests, proposals, project teams, credits and contribution tracking.
- Announcements, polls, feedback and governance mechanisms with eligibility and audit trails.
- Direct messaging or external chat integrations only through approved privacy-aware capabilities.
- Provide reporting, blocking, moderation, appeals and safeguarding processes.

### 4.10 1p Artist Supporting Artist Movement

- Optional, voluntary, transparent contribution programme, disabled by default for new tenants unless deliberately configured.
- Artists can opt in/out and select eligible recipients or an agreed allocation rule.
- No compulsory subscriptions, no deduction from earned royalties and no guaranteed benefit or return.
- Record contribution authorisation, amount, currency, source, recipient, timestamp, status, reversal/refund and audit evidence.
- Display separate gross contributions, fees (if any), transfers, refunds and programme balance.
- Contributions must be explicit payments or authorised transfers, not silent ledger deductions.
- Define operational, safeguarding, payment-provider and legal arrangements before activating real money flows.
- Support a nominal one-penny contribution but allow configurable currency/minimums appropriate to payment rails; do not hardcode GBP-only behaviour.

### 4.11 Marketing, commerce and analytics

- Artist campaigns, press releases, EPKs, approved images/audio/video, promotional calendar and campaign analytics.
- Integrate existing CRM campaign functionality and social connectors only where provider permissions and API availability are confirmed.
- Artist merchandise catalogues, orders, fulfilment, returns and revenue attribution through Liberu Ecommerce.
- Artist, release, catalogue, label, community, royalty and campaign analytics with consent and role-aware access.

## 5. Proposed package decomposition

Potential music domain packages:

- music-labels
- music-artists
- music-applications
- music-agreements
- music-rights
- music-works
- music-recordings
- music-catalogue
- music-production
- music-releases
- music-distribution-contracts
- music-distribution-manual
- music-distribution-provider-{provider}
- music-royalty-contracts
- music-royalty-engine
- music-royalty-statements
- music-opportunities
- music-artist-development
- music-community-extensions
- music-collaboration-extensions
- music-supporting-artist
- music-marketing-extensions
- music-reporting

Optional one-to-one presentation/API adapters should be created only where a real interface needs exists. Avoid creating empty package families simply to mirror a pattern.

## 6. Domain model (initial)

Core entities:

- Label, LabelDomain, LabelSetting, LabelMembership, LabelRole, LabelInvitation.
- Artist, ArtistIdentity, ArtistProfile, ArtistContact, ArtistApplication, ArtistOnboarding, ArtistStatusHistory, RosterPolicy, RosterReservation.
- Agreement, AgreementParty, AgreementVersion, AgreementTerm, AgreementSchedule, AgreementSignature, AgreementNotice, AgreementEvent.
- RightsHolder, RightsInterest, RightsGrant, RightsRestriction, RightsEvidence, RightsDispute, RightsTerritory, RightsUse.
- MusicalWork, WorkContributor, Recording, RecordingVersion, RecordingContributor, RecordingRight, Track, Release, ReleaseTrack, ReleaseAsset, ReleaseIdentifier, CatalogueIdentifier.
- ProductionProject, ProductionTask, Session, MediaAssetReference, ReviewRequest, ReviewComment, Approval.
- DistributionProvider, ProviderCapability, Delivery, DeliveryItem, DeliveryAttempt, DeliveryEvent, TakedownRequest.
- RoyaltyAgreement, RoyaltySplit, RevenueSource, RevenueImportBatch, RevenueSourceRow, Deduction, RecoupmentAccount, RoyaltyCalculation, RoyaltyCalculationLine, RoyaltyStatement, RoyaltyStatementLine, RoyaltyPayment, RoyaltyAdjustment, RoyaltyDispute.
- DevelopmentPlan, DevelopmentGoal, MentoringRelationship, LearningPathReference, Opportunity, OpportunityApplication.
- SupportingArtistProgramme, ContributionAuthorisation, Contribution, ContributionAllocation, ContributionTransfer, ContributionReversal.
- CampaignReference, PressKit, PromotionalAsset, Event, CollaborationRequest, ModerationCase.
- Audit event and outbox/inbox records where owned by shared infrastructure.

Use stable UUID/ULID identifiers, tenant/label scope, actor attribution, timestamps, soft deletion only where domain/legal requirements permit, and database constraints for invariants. Use foreign keys and unique constraints aligned to the chosen database strategy.

Avoid making every table a generic JSON document. Use relational fields for invariants and searchable attributes; reserve JSON for extensible metadata.

## 7. Tenancy and authorisation

- Every label-owned record has an explicit tenant/label ownership path.
- Actor context is derived from authenticated membership and verified host routing; never accept a tenant ID supplied by an untrusted client as proof of access.
- Missing tenant context fails closed for label-owned data.
- Enforce tenant ownership in policies/actions/queries and database constraints where practical, not only UI visibility or global scopes.
- Composite unique keys and foreign keys should include tenant identity for tenant-owned relationships where appropriate.
- Queue jobs persist trusted tenant identity and restore/clear it in finally blocks.
- Scheduled tasks must iterate explicitly authorised tenants.
- Cache keys, search indexes, exports, media links, notifications and webhooks must be tenant-scoped.
- Test cross-tenant attempts for reads, writes, nested relationships, bulk operations, reports and file access.
- Super-administrator cross-tenant access requires explicit audited break-glass permission.

## 8. Financial and royalty invariants

- Never mutate an issued statement; issue a separately linked adjustment or replacement.
- Every calculation records source batch/rows, contract and split versions, policy version, calculation software version, FX rate/source/date and rounding method.
- Use exact decimal arithmetic and currency minor-unit rules. Define how fractional pennies are carried, rounded and allocated.
- Enforce balanced journal entries through ERP integration; failed posting leaves a retryable, reconcilable integration state.
- Use idempotency keys for imports, calculations, payment instructions and provider webhooks.
- Require explicit approval for manual overrides, deductions, write-offs and changes to signed split terms.
- Preserve original and corrected imported data for audit.
- Separate royalty liabilities, artist payments, label revenue, campaign spend and voluntary contributions.

## 9. User interfaces

- Platform super-admin panel: installations, tenants, entitlements, provider health and security diagnostics.
- Label owner/management panel: roster, agreements, catalogue, releases, finance and reporting.
- Artist portal: profile, onboarding, agreements, catalogue credits, release status, statements, learning, opportunities and community.
- Finance/royalty panel: imports, calculation runs, exceptions, statement approvals, payment processing and reconciliation.
- Marketing panel: campaigns, EPKs, promotional assets and schedules.
- Producer/collaborator portal: scoped project files, tasks, approvals and credits.
- Public website and artist profiles: CMS-powered, consent-aware, publishable content.

Use Filament 5 adapters for administrative resources and Livewire 4 for interactive portals where appropriate. Public APIs use Sanctum and explicit resource authorization. Do not expose internal IDs or private file URLs unnecessarily.

## 10. Microphone Kennel initial configuration

- Brand: Microphone Kennel Productions.
- Identity: “10 ARTISTS. 1 FAMILY. 1 MOVEMENT.” and “ARTISTS SUPPORTING ARTISTS.”
- Roster maximum: 10 signed artists.
- No compulsory artist subscriptions.
- Artist ownership of original music and masters unless expressly varied by signed agreement.
- Transparent royalty agreements and statements.
- Voluntary 1p Artist Supporting Artist Movement.
- Artist voice in community decisions.
- No hidden charges or guaranteed financial rewards.

All of these are tenant configuration/business policies, not product-wide constants.

## 11. Initial security, compliance and operational requirements

- Data minimisation, purpose limitation, retention schedule, access/export/correction/deletion workflows and consent/legal-basis records.
- Special controls for legal identity, financial details, contracts and unreleased recordings.
- Encryption in transit and at rest where supported; secrets in approved secret stores.
- MFA for privileged roles, secure sessions, least privilege and audit logging.
- Malware scanning, private object storage, short-lived signed URLs and download audit.
- Backups, tested restoration, encryption, RPO/RTO targets and operational runbooks.
- Rate limits, idempotency, replay protection, webhook signature verification and outbox/inbox processing.
- Accessibility, localisation, time zone correctness and mobile-responsive design.
- Legal review for UK copyright, performer rights, royalty handling, electronic signatures, payment services, tax and data protection before production launch.

## 12. External integrations

Investigate and verify each provider independently. Produce a provider matrix recording API availability, developer terms, auth model, supported operations, rate limits, regions, commercial fees, sandbox, webhooks and manual fallback.

Potential categories:
- Digital distributors and aggregators.
- DSP/reporting providers.
- PROs, neighbouring-rights and publishing administrators.
- ISRC/UPC registration sources and metadata services.
- E-signature services.
- Payment providers and bank feeds.
- Social networks, mailing systems and press contacts.
- Audio analysis, transcoding and object-storage providers.

No integration should be described as supported until its credentials, terms and test environment have been verified.

## 13. Acceptance criteria for first customer release

At minimum:
1. A label can configure itself, staff and a maximum roster capacity.
2. Artist application, acceptance, agreement, onboarding and offboarding are auditable.
3. A label can catalogue a work, recording, contributors, rights and assets.
4. Ownership, credits and splits can be evidenced and versioned.
5. Releases can be planned, validated, manually delivered and tracked.
6. A distributor delivery can be retried/reconciled without duplicate records.
7. Revenue reports can be imported, validated, deduplicated and reconciled.
8. Royalty calculations are reproducible and explain every line.
9. Statements require approval and cannot be silently rewritten after issue.
10. Artist payments can be tracked and matched to ERP/bank records.
11. Artists can view only authorised personal, contractual and financial records.
12. The voluntary support movement can be enabled, opted into, reported and reconciled without royalty deductions.
13. Community moderation and artist development workflows operate.
14. Disabling optional modules does not prevent core label, artist, catalogue or release operations.
15. Tenant isolation, backup/restore, audit and security acceptance tests pass.

## 14. Discovery and development gates

Do not begin broad application implementation until these outputs are reviewed:

1. Repository inventory and canonical naming reconciliation.
2. Source-level audit of every candidate package, including tests, public APIs, migrations, dependencies and security.
3. Reuse matrix with evidence-based statuses.
4. Product scope and non-functional requirements.
5. Bounded-context/domain model and state machines.
6. Tenancy and authorisation threat model.
7. Database schema and data lifecycle/retention design.
8. Package graph, manifests and public contract specifications.
9. Accounting/royalty integration and reconciliation design.
10. Distribution/payment/e-signature provider verification.
11. Phased implementation roadmap and acceptance test plan.

Recommended delivery phases:
- Phase 0: Discovery and architecture approval.
- Phase 1: Label, identity, tenancy, artist applications and roster.
- Phase 2: Agreements, rights, catalogue and media.
- Phase 3: Release planning and manual distribution.
- Phase 4: Royalty engine, statements and Accounting ERP integration.
- Phase 5: Artist portal, education, community and 1p programme.
- Phase 6: Provider integrations, marketing, ecommerce, analytics and SaaS operations.

No repository creation, package publishing, schema changes or code generation is implied by this blueprint. Those are separate implementation decisions after discovery approval.
