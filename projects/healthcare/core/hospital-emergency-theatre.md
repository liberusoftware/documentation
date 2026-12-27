# Liberu Health Core: Emergency Department & Theatre Workflows

- **Package identifier:** `module-healthcare-hospital-emergency-theatre`
- **Product family:** Liberu Hospital
- **Feature specification:** [features/hospital-emergency-theatre.md](../features/hospital-emergency-theatre.md)

## Domain & Persistence Contract
- **Owns:** ED triage/acuity tracking, resus/cubicle board, operating theatre scheduling, and perioperative checklists.
- **Tables / entities:** `ed_attendances, triage_assessments, theatre_sessions, surgical_cases, perioperative_checklists` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
