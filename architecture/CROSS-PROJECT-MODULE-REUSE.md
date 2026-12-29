# Liberu cross-project module ownership and duplication analysis

**Scope:** Banking, Healthcare, Music DAW and Music Label. **Status:** target architecture and documentation-level overlap assessment, not proof of implementation.

## Decision rule

A capability is a true duplicate only when two modules own the same business concept, authoritative data, invariants and lifecycle. Similar screens or nouns are not enough. One canonical owner must own each invariant. Other products consume versioned commands, queries, events or APIs; they must not copy its tables, migrations, policy logic or calculations.

## Overlap matrix

| Capability | Banking | Healthcare | Music DAW | Music Label | Decision |
|---|---|---|---|---|---|
| Login, MFA, sessions, OIDC | Uses | Uses | Uses | Uses | **True shared capability.** Platform Identity owns authentication. Customer, patient, practitioner, artist and workforce records remain separate domain identities. |
| Roles and authorization | Customer, business approver, operator | Workforce, care relationship, purpose, emergency access | Workspace owner/editor/reviewer | Label/imprint/artist/manager/finance approver | **Shared policy engine, distinct policy models.** Healthcare ABAC and banking maker-checker rules remain product-owned. |
| Tenancy and organisations | Customer/business/legal entity/brand | Provider/organisation/site/department/care team | Workspace/project | Label/imprint/roster | **Shared primitives, distinct hierarchies.** Platform tenancy resolves tenant context; each product owns its domain structure. |
| Audit and provenance | Financial/security/compliance evidence | Clinical access, signatures, amendments | Project/revision/asset history | Rights, agreements, releases, royalty approvals | **Shared append-only audit infrastructure; distinct event schemas, retention and evidence policies.** |
| Files and object storage | KYC evidence, statements, receipts | Clinical documents and attachments | Audio, samples, presets, renders | Masters, artwork, agreements, delivery packages | **True shared storage capability.** Platform owns bytes, encryption, scanning, checksums and signed access; products own metadata, authorization context and retention semantics. |
| Media processing | Document/statement previews | Document conversion; DICOM is specialist | Waveform, DSP, render, transcoding | Audio/artwork validation, delivery packaging | **Partial overlap.** Generic job/media primitives may be shared; native audio runtime and DICOM/PACS remain specialist. |
| Notifications, webhooks, jobs | Payment/security alerts | Appointments/results/care notices | Invitations/review/render completion | Release/royalty/rights notices | **Shared delivery infrastructure; product-owned triggers, templates, urgency and consent.** |
| Search | Customers/accounts/transactions | Patients/practitioners/clinical records | Projects/tracks/presets/samples | Artists/works/releases/rights | **Shared search infrastructure; product-owned indexes and authorization filters.** |
| Reporting and analytics | Spend/risk/treasury | Clinical quality/operations/outcomes | Usage/performance/render metrics | Streaming/territory/campaign/royalty | **Shared pipeline only.** Metric definitions and governed datasets remain domain-owned. |
| Scheduling | Standing orders/settlement windows | Appointments/theatre/staff schedules | Musical timeline/transport/tempo | Release/campaign/tour dates | **Not duplicates.** Calendar primitives may be shared; business semantics are distinct. |
| Person/customer records | Customer/beneficiary/business owner | Patient/practitioner/representative | User/contributor/workspace member | Artist/songwriter/producer/manager/rights holder | **Do not build a universal person module.** Shared identity resolution can link verified identities; domain registries remain separate. |
| Payments and payouts | Payment rails, accounts, cards, FX | Patient/insurer invoices and refunds | Optional subscription entitlement | Royalty obligations and artist payouts | **Related, not duplicates.** Banking owns payment initiation/settlement; Billing owns invoices/subscriptions; Accounting owns GL/AP/AR; Label owns royalty calculation. |
| Ledger/accounting | Real-time double-entry ledger | Claims/billing integration | No native financial ledger | Royalty calculations/recoupment | **Do not duplicate financial authority.** Banking ledger is a financial sub-ledger; Accounting ERP owns GL; Label owns royalty obligations, not a replacement GL. |
| Agreements, consent, rights | Customer terms and mandates | Patient consent/legal basis/disclosure | Asset licence/provenance | Recording, distribution, publishing, master and sync rights | **Similar workflow, distinct legal models.** Reuse document/signature workflow, never schemas or domain rules. |
| Catalogue/reference data | Currency, country, rail, instrument | Clinical terminologies and medication catalogue | Instruments, plugins, presets, samples | Works, recordings, releases, identifiers | **Not duplicates.** Reuse import/versioning framework; keep separate governed catalogues. |
| Collaboration | Business approvals/case handoffs | Care-team coordination with PHI restrictions | Musical revision branches and position-anchored review | A&R, artist and release approvals | **Shared primitives, distinct workflows.** DAW requires revision anchors; healthcare requires care relationship and PHI controls. |

## Canonical ownership

### Platform foundation — one implementation
Identity/authentication/MFA/session; authorization engine and permission primitives; tenancy context and organisation membership primitives; audit transport and immutable event storage; files-media/object storage/scanning/signed access; notifications; webhooks/integration delivery; settings/localization/feature flags/module manager; search infrastructure; import/export; job orchestration; observability; secrets references; generic document versioning and signature-provider adapters where appropriate.

The platform does **not** own patient records, bank accounts, payment ledgers, clinical consent, music works, DAW sessions, masters, label rights or royalty balances.

### Product-owned capabilities
- **Banking:** customer KYC/KYB, accounts, ledger, holds, FX, payments, cards, crypto, brokerage, credit, treasury, AML/fraud and open banking.
- **Healthcare:** patient/practitioner registries, clinical record, prescribing, hospital, pharmacy, laboratory, pharma, clinical consent, terminology and FHIR/HL7/DICOM.
- **Music DAW:** project/session model, audio engine, devices, recording, arrangement, MIDI, instruments, plugin hosting, mixer, automation, rendering and musical collaboration.
- **Music Label:** roster, A&R, repertoire, agreements, rights/splits, release lifecycle, DDEX, royalties, sync, campaigns, touring/merch and artist portal.

## Required integration boundaries

1. **Banking to Accounting/Billing:** Banking emits settlement/posting facts; Accounting owns GL journal policy; Billing owns invoices/subscriptions. A banking ledger is not the enterprise GL.
2. **Healthcare to Accounting/Billing:** Healthcare emits approved invoice/claim and settlement facts; clinical records and clinical consent never enter generic billing tables.
3. **Label to Accounting/Ecommerce/CRM/CMS:** Label owns rights, repertoire and royalty calculations; Accounting owns GL/payout execution; Ecommerce owns orders/fulfilment; CRM owns general contacts/pipelines; CMS owns publishing.
4. **DAW to Label:** optional, versioned, one-way, read-only DawMasterHandoffContract for approved masters/stems and approved metadata. Label never writes DAW session tables; DAW never owns artist contracts, label rights or royalties.
5. **DAW to Files Media:** storage owns bytes and access delivery; DAW owns session references, source-take lineage, revision semantics and musical metadata.
6. **Healthcare to Files Media:** storage owns bytes; Healthcare owns patient/document association, classification, consent/legal basis, retention, clinical signature and disclosure authorization.

## Duplication findings

### Confirmed duplication risks to eliminate
- Product-local copies of login, MFA, sessions and role tables.
- Product-local tenancy resolution and organisation membership with inconsistent fail-open behavior.
- Four independent file-upload/storage/scanning/signed-URL implementations.
- Reimplemented notifications, webhooks, search, import/export, background jobs and audit transport.
- Music Label copying DAW media-library, project/session or collaboration storage instead of using the optional handoff and platform media contracts.
- Product-local invoice/subscription engines rather than consuming Billing.

### Similar names that are not duplicates
- Banking double-entry ledger vs Label royalty statements: separate responsibilities; payout/GL posting uses financial contracts.
- Healthcare consent vs Label rights/licensing vs Banking mandates: different legal concepts and evidence.
- Healthcare appointment scheduling vs Label release/tour scheduling vs DAW tempo/transport: distinct.
- DAW media library vs Label release catalogue: asset repository vs commercial repertoire/release catalogue.
- Customer identity vs patient registry vs artist roster: distinct domain subjects.
- Healthcare terminology vs Banking currency/rail reference data vs music catalogue identifiers: distinct.

## Module authoring rules

Every module specification must declare: canonical owner, capability and non-goals, aggregates/identifiers, schema ownership, commands/actions, queries/read models, events/schema versions, invariants, authorization context, dependencies, public contracts, data classification/retention, failure/replay behavior, disablement/migration behavior, observability and executable acceptance tests.

No cross-module table writes or circular dependencies. Consumers must tolerate retries, duplicate delivery, version skew and unavailable providers. Disablement is allowed only when dependants are absent or an explicit degraded mode exists; it must never silently delete data.

Track proposed, scaffolded, implemented, verified and released separately. A README, module specification or repository name is not implementation evidence.
