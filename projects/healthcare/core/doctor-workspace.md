# Liberu Health Core: Liberu Doctor Clinician Workspace

- **Package identifier:** `module-healthcare-doctor-workspace`
- **Product family:** Liberu Doctor
- **Feature specification:** [features/doctor-workspace.md](../features/doctor-workspace.md)

## Domain & Persistence Contract
- **Owns:** Clinician task queues, consultation cockpit, prescribing & investigation shortcuts, results inbox, and referral tracking.
- **Tables / entities:** `clinician_worklists, task_queues, result_acknowledgements, clinical_inbox_items` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
