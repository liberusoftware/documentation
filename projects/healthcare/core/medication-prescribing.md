# Liberu Health Core: Medication Catalogue & Prescribing

- **Package identifier:** `module-healthcare-medication-prescribing`
- **Product family:** Liberu Clinical
- **Feature specification:** [features/medication-prescribing.md](../features/medication-prescribing.md)

## Domain & Persistence Contract
- **Owns:** dm+d medication catalogue, prescribing decisions, prescription requests, reconciliation, and interaction/allergy checks.
- **Tables / entities:** `medication_products, medication_requests, prescription_items, medication_statements, reconciliations` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.
