# Liberu Health Core: Scheduling & Appointments

- **Package identifier:** `module-healthcare-scheduling-appointments`
- **Product family:** Liberu Clinical
- **Feature specification:** [features/scheduling-appointments.md](../features/scheduling-appointments.md)

## Domain & Persistence Contract
- **Owns:** Clinician schedules, bookable slots, outpatient appointments, check-in, attendance tracking, and follow-up recall.
- **Tables / entities:** `schedules, slots, appointments, appointment_participants, attendance_events` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.
