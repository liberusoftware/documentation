# Liberu Music Label — Architecture & Domain Boundaries

## Modular Monolith & Bounded Contexts
Each of the 14 label modules owns its PostgreSQL schema/tables, migrations, invariants, policies, actions, queries, and transactional outbox events. Multi-imprint tenancy uses `team_id` / `imprint_id` with fail-closed server-side resolution and `404` cross-tenant concealment.

## Financial & Identifier Integrity
- Use integer minor units (`i64`/`int64`) + ISO-4217 currency for all advances, recoupment balances, and royalty payouts; use fixed-point basis points (`0..10000`) for ownership splits totaling exactly `10000` (100.00%).
- Validate ISRC, ISWC, UPC/EAN, IPI, and ISNI formats at domain boundaries.
- Store audio masters, stems, and artwork in encrypted S3-compatible object storage with SHA-256 checksums, never in SQL blobs.


## Application composition and bounded contexts

The label platform is a modular monolith whose domain modules own recording, artist, release, rights, royalty and operational data. Keep the 14 module boundaries explicit and use application contracts for cross-module commands; do not let Filament, Livewire, Inertia, API, Rust or Go adapters write directly into another module's tables. Typical contexts include artist and contributor identity, label/imprint, repertoire and works, recordings and masters, releases and distribution, rights/ownership, contracts and deal terms, royalty accounting, statements and recoupment, campaign/promotion, analytics and audit. Confirm each capability against its module specification before treating this illustrative grouping as a provisioned module.

## Release and rights lifecycle

Model release preparation as explicit state transitions, for example draft → metadata review → rights clearance → artwork/audio approval → scheduled → delivered → live → takedown/archived. Each transition records actor, timestamp, reason and evidence. A release cannot be delivered until required recording identifiers, ownership splits, territories, release dates, artwork and master assets pass validation. Corrections after delivery create a versioned amendment or takedown workflow rather than silently mutating the delivered snapshot.

Treat ISRC, ISWC, UPC/EAN, IPI and ISNI as typed identifiers with issuer/format validation and uniqueness rules appropriate to their scope. Keep composition/work ownership separate from sound-recording ownership and performer/contributor credits. Rights assertions need territory, usage, effective dates, source evidence and dispute status; do not collapse them into a single percentage field.

## Royalty and recoupment workflow

Royalty calculations consume immutable usage/sales statements, contract terms and effective-dated ownership splits. Preserve source statement identifiers and checksums, ingestion batch, currency, territory, usage period, adjustments and calculation version. Calculate using integer minor units and fixed-point basis points; define deterministic rounding and residual allocation so statement totals reconcile exactly. Advances and recoupment balances are ledgered movements, not mutable display totals.

A royalty run should be reproducible from retained inputs and a versioned calculation policy. Its lifecycle should distinguish imported, validated, calculated, reviewed, approved, payable, paid and reversed/disputed states. Approval and payment are separate permissions; payout execution uses idempotency keys and provider references. Never recalculate a previously approved statement in place—issue a superseding run with a traceable relationship.

## Asset storage and distribution integration

Store masters, stems, artwork and delivery packages in encrypted object storage with immutable object versions, SHA-256 checksums, media metadata, access policy and retention rules. SQL stores metadata and references, not large binary payloads. Generate expiring authorized download URLs; never expose permanent public object paths for unreleased assets.

Distribution partners are external systems. Use durable delivery jobs, partner-specific adapters, request/response evidence, idempotent delivery identifiers, bounded retries and explicit accepted/rejected/needs-correction states. A timeout after partner acceptance is an uncertain outcome: reconcile using the partner reference before resubmitting.

## API, security and operations

Expose versioned OpenAPI 3.1 contracts with RFC 9457 errors, pagination, audit correlation, idempotency and revision checks. Tenant/imprint context is resolved server-side; every query, object lookup, background job and export is scoped to the authorized label/imprint. Apply least privilege to artist managers, A&R, rights administrators, royalty analysts, finance approvers and distribution operators. Protect unreleased content, personal data, contracts and payout details with encryption, access logging and redaction.

Publish domain events through a transactional outbox. Consumers must be idempotent and preserve event version and source identifiers. Monitor delivery backlog, failed partner submissions, royalty-run age, reconciliation exceptions, payout failures, asset integrity and outbox lag. Test rights/territory boundaries, split totals, deterministic royalty rounding, duplicate ingestion, partner timeouts, tenant isolation, approval separation, asset authorization and restore/replay procedures across all presentation adapters.
