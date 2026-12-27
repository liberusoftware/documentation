# Liberu Health Core: Patient Registry & Identity Matching

- **Package identifier:** `module-healthcare-patient-registry`
- **Product family:** Shared Foundation
- **Feature specification:** [features/patient-registry.md](../features/patient-registry.md)

## Domain & Persistence Contract
- **Owns:** Master patient index, demographics, NHS/national identifiers, contacts, representatives, and governed duplicate resolution.
- **Tables / entities:** `patients, patient_identifiers, patient_names, patient_addresses, representatives, identity_matches` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.
