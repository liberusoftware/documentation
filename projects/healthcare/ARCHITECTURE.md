# Liberu Health — Architecture and Technical Design

## Architecture overview
Start with a modular monolith, explicit domain boundaries and independently versioned packages. Split a capability into a service only when independent scaling, security boundary, deployment ownership, integration isolation or availability justify the operational cost. Product applications compose the same domain contracts.

Layers: product applications and experience clients; application composition/workflow orchestration; domain capabilities and policy decisions; persistence adapters and transactional outbox; interoperability adapters (FHIR, HL7 v2, DICOM, terminology and national services); platform infrastructure (identity, tenant context, audit, documents, queues and observability).

## Canonical domain boundaries
| Domain | Owns | Must not own |
| --- | --- | --- |
| Identity/access | Login, MFA, sessions, identity assurance, access policy | Patient clinical identity |
| Patient registry | Patient identity, identifiers, demographics, representatives, matching | Authentication credentials |
| Practitioner registry | Practitioner identity, qualifications, registrations, affiliations | Encounter content |
| Organisations | Provider organisations, sites, departments, locations | Patient records |
| Scheduling | Slots, appointments, resources, attendance and events | Clinical conclusions |
| Clinical records | Encounters, notes, diagnoses, observations, allergies, procedures and care plans | Dispensing inventory |
| Medication | Requests, prescribing workflow, dispense, administration and reconciliation | General stock ledger |
| Laboratory | Orders, specimens, analytical workflow and results | Patient master identity |
| Hospital operations | Admissions, beds, wards, transfers, theatre and discharge | Clinical terminology master |
| Pharmacy operations | Dispensing, stock, controlled-drug workflow and counselling | Prescribing decision ownership |
| Pharma quality | Product, manufacturing, batch, quality, regulatory and safety case workflows | Provider patient record |
| Consent/governance | Consent, legal basis, disclosure, access review and retention | Login identity |
| Audit/provenance | Append-only history, access events and record provenance | Domain-owned clinical decisions |
| Interoperability | External protocol mapping, validation, routing and reconciliation | Internal domain business rules |
| Reporting | Governed read models and aggregates | Authoritative write model |

Each capability owns its schema and write operations. Cross-domain communication uses public application contracts, domain events or explicit API operations. No cross-domain table writes.

## Tenant and organisation model
Support platform tenant, provider organisation, legal entity, site, department, care team and location. A user may belong to multiple organisations/sites; a patient may receive care from multiple providers; a practitioner may have multiple registrations/affiliations. Patient identity is not globally unique by email or telephone.

Resolve tenant context from authenticated membership and server-side policy, never arbitrary client identifiers. Tenant-owned rows carry the correct ownership key. Enforce scoping in query/repository boundaries and use PostgreSQL row-level security as defense in depth where appropriate. Test cross-tenant access on APIs, queues, exports and background jobs.

## Persistence and logical entities
PostgreSQL is the preferred authoritative transactional store. Use UUIDv7 or equivalent identifiers, UTC timestamps plus explicit clinical effective time/timezone, foreign keys, unique/check constraints, composite indexes and optimistic concurrency/version fields. JSON is for variable extension payloads, not a substitute for relational integrity.

Logical entities include tenants, organisations, sites, departments, locations, teams, users, memberships, roles and permissions; patients, identifiers, names, addresses, contacts, representatives and identity matches; practitioners, registrations, qualifications and affiliations; appointments, participants, resources, schedules, slots, attendance and events; encounters, participants, notes, note versions, diagnoses, conditions, observations, allergies, procedures, care plans, referrals and documents; medication products, ingredients, requests, items, authorisations, dispenses, administrations, statements, reconciliations and alerts; service requests, specimens, containers, lab tasks, results, components, reference ranges and methods; consent records, provisions, decisions, withdrawals and legal bases; audit/access/provenance/signature/retention/export records.

Use separate schemas/databases only where customer deployment, residency, performance, security or lifecycle justifies them. Redis is cache, locks, queues and ephemeral coordination, never the sole source of truth. Encrypted object storage holds documents and binary content with metadata and retention controls.

## Transactions and events
Commit state changes and outbox event in one transaction. Delivery is at least once; consumers are idempotent. Events carry stable ID, aggregate ID, schema version, occurred/recorded times and trace/correlation IDs. Do not publish PHI in general-purpose buses; publish protected references. Define retry, dead-letter, replay, deduplication and reconciliation. Use optimistic concurrency and idempotency keys for retried writes.

## API and interoperability
Public REST uses versioned /api/v1 routes, OpenAPI 3.1, OAuth2/OIDC, scoped access tokens, RFC 9457 Problem Details, pagination, filtering, rate limits, idempotency keys, ETags/If-Match and audit correlation.

Provide FHIR R4 resources and profiles through a dedicated adapter. Pin the applicable UK Core profile version at integration time; FHIR is an exchange representation, not necessarily the persistence model. Maintain mappings, terminology bindings, validation and round-trip tests. HL7 v2 interfaces specify message types, event triggers, acknowledgements, retries, replay, mappings and reconciliation. DICOM interfaces specify worklists, imaging references, storage, query/retrieve, transfer syntax, patient matching and audit. Keep imaging binaries in PACS/VNA/object storage, not the core clinical relational schema.

Terminology support should include SNOMED CT, dm+d, ICD-10, OPCS-4, LOINC and UCUM where applicable, with licensing and release governance. Use NHS and national identifiers only under relevant legal, technical and policy controls.

## Security
OIDC/OAuth2, MFA, least privilege, RBAC plus ABAC using tenant, organisation, care relationship, purpose, sensitivity, consent/legal basis and practitioner status. Step-up authentication for sensitive actions. Break-glass requires reason, bounded scope/time, immediate audit and retrospective review. Protect service traffic with workload identity or mTLS where appropriate. Encrypt transit and rest; manage keys/secrets outside source.

## Reporting and search
Patient search supports safe identity matching and governed duplicate resolution, never unsafe auto-merge. Search indexes and caches preserve tenant/audience boundaries. Reporting uses governed read models, minimum-necessary data and disclosure controls. De-identification/pseudonymisation must be designed and tested.

## Deployment
Support multi-tenant SaaS, dedicated cloud, private cloud and customer-controlled/on-premises. Use containers, declarative configuration, secret management, health checks, migrations, backup/restore and disaster recovery. Separate production, staging, test and development data. Synthetic data is default outside production.

## Technology-neutral contracts
Define contracts in OpenAPI/JSON Schema and, where useful, Protocol Buffers or AsyncAPI. Rust and Go hosts must conform to the same observable behavior as PHP/Laravel hosts. Contract tests are authoritative; no language-specific schema becomes a competing source of truth.
