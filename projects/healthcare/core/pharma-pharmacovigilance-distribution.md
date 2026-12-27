# Liberu Health Core: Pharmacovigilance, Recalls & GDP Distribution

- **Package identifier:** `module-healthcare-pharma-pharmacovigilance-distribution`
- **Product family:** Liberu Pharma
- **Feature specification:** [features/pharma-pharmacovigilance-distribution.md](../features/pharma-pharmacovigilance-distribution.md)

## Domain & Persistence Contract
- **Owns:** Safety signals, adverse-event case processing, product recalls, serialisation, GDP distribution, and cold-chain monitoring.
- **Tables / entities:** `safety_signals, pv_cases, recall_notices, serialised_units, distribution_shipments, cold_chain_excursions` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.
