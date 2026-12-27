# Liberu Health Core: Practitioner Registry & Registrations

- **Package identifier:** `module-healthcare-practitioner-registry`
- **Product family:** Shared Foundation
- **Feature specification:** [features/practitioner-registry.md](../features/practitioner-registry.md)

## Domain & Persistence Contract
- **Owns:** Clinician profiles, professional registrations (GMC, NMC, GPhC, HCPC), qualifications, specialties, and site affiliations.
- **Tables / entities:** `practitioners, practitioner_registrations, qualifications, practitioner_affiliations` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.
