# Liberu Health Core: Audit, Provenance & Record Signing

- **Package identifier:** `module-healthcare-audit-provenance`
- **Product family:** Shared Foundation
- **Feature specification:** [features/audit-provenance.md](../features/audit-provenance.md)

## Domain & Persistence Contract
- **Owns:** Append-only tamper-evident clinical audit log, record provenance, digital signatures, version history, and amendment reasons.
- **Tables / entities:** `audit_events, provenance_records, record_signatures, amendment_history, retention_policies` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
