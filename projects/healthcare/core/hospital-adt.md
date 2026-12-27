# Liberu Health Core: Hospital ADT, Wards & Bed Management

- **Package identifier:** `module-healthcare-hospital-adt`
- **Product family:** Liberu Hospital
- **Feature specification:** [features/hospital-adt.md](../features/hospital-adt.md)

## Domain & Persistence Contract
- **Owns:** Inpatient admissions, discharges, inter-ward transfers, ward capacity, bed allocation, and discharge planning.
- **Tables / entities:** `admissions, transfers, discharges, wards, beds, bed_allocations` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
