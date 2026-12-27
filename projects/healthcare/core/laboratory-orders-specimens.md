# Liberu Health Core: Laboratory Orders & Specimen Chain of Custody

- **Package identifier:** `module-healthcare-laboratory-orders-specimens`
- **Product family:** Liberu Laboratory
- **Feature specification:** [features/laboratory-orders-specimens.md](../features/laboratory-orders-specimens.md)

## Domain & Persistence Contract
- **Owns:** Investigation order intake, priority routing, specimen collection, labelling, chain of custody, and accessioning.
- **Tables / entities:** `lab_orders, specimens, specimen_containers, custody_events, accession_records` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
