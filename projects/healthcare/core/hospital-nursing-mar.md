# Liberu Health Core: Nursing Observations & eMAR

- **Package identifier:** `module-healthcare-hospital-nursing-mar`
- **Product family:** Liberu Hospital
- **Feature specification:** [features/hospital-nursing-mar.md](../features/hospital-nursing-mar.md)

## Domain & Persistence Contract
- **Owns:** Inpatient nursing observations (NEWS2), care rounding, and electronic Medication Administration Record (eMAR).
- **Tables / entities:** `nursing_observations, early_warning_scores, medication_administrations, mar_schedules` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
