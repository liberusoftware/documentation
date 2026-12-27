# Liberu Health Core: Pharma QMS, Deviations, CAPA & Submissions

- **Package identifier:** `module-healthcare-pharma-quality-regulatory`
- **Product family:** Liberu Pharma
- **Feature specification:** [features/pharma-quality-regulatory.md](../features/pharma-quality-regulatory.md)

## Domain & Persistence Contract
- **Owns:** In-process controls, deviations, CAPA, change control, QP quality release, stability studies, and regulatory submissions.
- **Tables / entities:** `in_process_controls, deviations, capas, change_controls, quality_releases, stability_studies` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
