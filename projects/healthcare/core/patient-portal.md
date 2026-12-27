# Liberu Health Core: Liberu Patient Portal & Self-Service

- **Package identifier:** `module-healthcare-patient-portal`
- **Product family:** Liberu Patient
- **Feature specification:** [features/patient-portal.md](../features/patient-portal.md)

## Domain & Persistence Contract
- **Owns:** Patient-facing record summaries, appointment booking/viewing, secure messaging, consent management, and proxy access.
- **Tables / entities:** `portal_accounts, proxy_relationships, patient_messages, release_policies` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Strong identity proofing; respect record-release embargoes and proxy/representation boundaries; no domain logic in client.
