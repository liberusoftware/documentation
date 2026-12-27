# Liberu Health Core: Observations, Vitals, Allergies & Procedures

- **Package identifier:** `module-healthcare-observations-allergies`
- **Product family:** Liberu Clinical
- **Feature specification:** [features/observations-allergies.md](../features/observations-allergies.md)

## Domain & Persistence Contract
- **Owns:** Vital signs, clinical observations with UCUM units, allergies/adverse reactions, intolerances, and clinical procedures.
- **Tables / entities:** `observations, vital_sign_sets, allergies, adverse_reactions, procedures` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
