# Liberu Health Core: Encounters, Notes, Diagnoses & Referrals

- **Package identifier:** `module-healthcare-clinical-encounters`
- **Product family:** Liberu Clinical
- **Feature specification:** [features/clinical-encounters.md](../features/clinical-encounters.md)

## Domain & Persistence Contract
- **Owns:** Outpatient encounter lifecycle, signed consultation notes, problem lists, diagnoses, care plans, and referrals.
- **Tables / entities:** `encounters, clinical_notes, note_versions, diagnoses, care_plans, referrals` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
