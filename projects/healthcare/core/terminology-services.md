# Liberu Health Core: Terminology & Code Systems

- **Package identifier:** `module-healthcare-terminology-services`
- **Product family:** Shared Foundation
- **Feature specification:** [features/terminology-services.md](../features/terminology-services.md)

## Domain & Persistence Contract
- **Owns:** Versioned clinical terminologies (SNOMED CT, dm+d, ICD-10, OPCS-4, LOINC, UCUM), value sets, and concept mappings.
- **Tables / entities:** `code_systems, code_system_versions, concepts, value_sets, concept_maps` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Pin terminology release versions per record; preserve original code, system version, and display text.
