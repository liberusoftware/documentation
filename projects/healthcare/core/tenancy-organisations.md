# Liberu Health Core: Tenancy, Organisations & Locations

- **Package identifier:** `module-healthcare-tenancy-organisations`
- **Product family:** Shared Foundation
- **Feature specification:** [features/tenancy-organisations.md](../features/tenancy-organisations.md)

## Domain & Persistence Contract
- **Owns:** Platform tenants, provider organisations, legal entities, hospital sites, clinics, departments, wards, rooms, beds, and care teams.
- **Tables / entities:** `tenants, organisations, sites, departments, locations, care_teams, memberships` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
