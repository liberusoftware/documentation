# Liberu Health Core: Pharmacy Dispensing & Clinical Screening

- **Package identifier:** `module-healthcare-pharmacy-dispensing`
- **Product family:** Liberu Pharmacy
- **Feature specification:** [features/pharmacy-dispensing.md](../features/pharmacy-dispensing.md)

## Domain & Persistence Contract
- **Owns:** Prescription intake, patient/prescriber verification, clinical/legal checks, dispensing, substitution, and counselling.
- **Tables / entities:** `dispense_orders, clinical_checks, dispenses, substitutions, counselling_records, claims` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
