# Liberu Health Core: Laboratory Analytics, QC & Result Escalation

- **Package identifier:** `module-healthcare-laboratory-analytics-results`
- **Product family:** Liberu Laboratory
- **Feature specification:** [features/laboratory-analytics-results.md](../features/laboratory-analytics-results.md)

## Domain & Persistence Contract
- **Owns:** Analytical worklists, instrument interfaces, quality control, result validation, critical-result escalation, and reports.
- **Tables / entities:** `lab_worklists, qc_runs, lab_results, result_components, critical_escalations, lab_reports` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
