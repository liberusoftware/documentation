# Liberu Banking — Architecture & Domain Boundaries

## Modular Monolith & Bounded Contexts
Each of the 15 banking modules owns its PostgreSQL tables, migrations, domain invariants, policies, actions, queries, and transactional outbox events. Multi-brand/white-label tenancy uses `team_id` / `tenant_id` with fail-closed server-side resolution and `404` cross-tenant concealment.

## Financial & Ledger Integrity
- **Double-Entry Source of Truth:** All fiat, crypto, and brokerage cash movements settle through `double-entry-ledger` (`LedgerPostingContract`) where `sum(debits) == sum(credits)` per currency/asset.
- **Integer Minor/Atomic Units:** Use `int64` minor units + `ISO-4217` currency for fiat (e.g., cents/pence) and fixed-scale atomic units (`10^-8` / satoshis) for crypto and fractional shares—never floating-point arithmetic.
- **Idempotency & Concurrency:** Require `Idempotency-Key` on all payment, FX, card, crypto, and trade mutations; enforce optimistic concurrency (`version` / `ETag` + `If-Match`) and serializable/row-locked balance reservations.
- **Security & Tokenization:** Never store raw card PAN/CVV, private crypto keys, or unencrypted KYC documents in SQL tables; use tokenized vault/MPC references and encrypted object storage.


## Application composition and bounded contexts

The application is composed as a modular monolith. The domain modules remain the owners of their tables, invariants, policies and application commands; presentation hosts (Filament/Livewire, Inertia, API, Rust and Go) are adapters and must not introduce a second source of truth. The 15 module boundaries should be grouped around identity and customer lifecycle, accounts, ledger and posting, payments/transfers, cards, FX, digital assets, brokerage/trading, compliance/KYC, limits/risk, notifications and operational reconciliation according to the concrete module inventory.

A command that crosses module boundaries coordinates through explicit application contracts and domain events. Avoid direct writes into another module's tables. Publish externally visible events through a transactional outbox in the same database transaction as the state change; consumers must be idempotent and retain event identifiers, aggregate identifiers, schema versions and occurrence times.

## Transaction and ledger workflow

A financial command follows this sequence: authenticate actor and resolve tenant; authorize the requested capability; validate command and idempotency key; reserve or lock affected resources; persist balanced postings and aggregate revision; append audit and outbox records atomically; then return a stable operation/resource identifier. External payment, card, custody or market-provider calls run outside the database transaction through durable workflow state and idempotent provider references. Never hold a SQL transaction open while waiting on a remote provider.

The ledger is append-only after posting. Corrections use compensating postings with references to the original transaction, not destructive edits. Enforce per-currency/asset balance, account ownership, allowed account state, posting-period rules and unique idempotency constraints at the persistence boundary. Reconciliation compares internal ledger state with external statements/provider reports and records matched, unmatched, disputed and resolved states with operator evidence.

## API and presentation contracts

Expose versioned OpenAPI 3.1 endpoints through the API adapter. Read endpoints return tenant-scoped projections; command endpoints express business intent rather than exposing arbitrary model CRUD. Use RFC 9457 errors, pagination, explicit filtering, request correlation, idempotency keys and optimistic concurrency. Use `ETag`/`If-Match` for mutable resources and return `409` or `412` when a balance reservation or revision is stale.

Filament/Livewire and Inertia screens are operator/customer workflows over the same application contracts. Rust and Go hosts must preserve the same authorization, validation, transaction and event semantics; parity is demonstrated by contract and domain conformance tests, not by matching screen counts.

## Security, compliance and privacy

Apply least privilege and separation of duties to customer support, finance, risk and operations roles. Sensitive identity documents and provider payloads belong in encrypted object storage or approved vaults with retention and access audit, not unrestricted SQL columns or logs. Redact credentials, PAN, CVV, secrets and KYC content from telemetry. Require step-up authentication for high-risk operations and maintain immutable actor, tenant, reason and correlation metadata for privileged actions.

## Reliability, operations and testing

Use durable queues for provider workflows, retries with bounded exponential backoff and jitter, dead-letter handling, reconciliation jobs and operator-visible stuck-operation states. Define service-level objectives for API availability, payment command completion, reconciliation freshness and alert delivery. Monitor authorization denials, idempotency conflicts, outbox lag, provider latency/failures, ledger imbalance (which must remain zero) and reconciliation exceptions.

Test ledger invariants with property-based and concurrency tests; test tenant isolation and authorization at every adapter; test duplicate command delivery, provider timeout after acceptance, process restart, outbox replay and reconciliation drift. Use PostgreSQL integration tests for locks, constraints and transaction semantics. Release evidence must include schema migration/rollback review, API compatibility, security checks, backup/restore and operational runbooks.
