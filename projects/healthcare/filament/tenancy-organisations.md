# Liberu Health Laravel + Filament 5: Tenancy, Organisations & Locations

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/tenancy-organisations.md) · [Core](../core/tenancy-organisations.md) · [API](../api/tenancy-organisations.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `tenants, organisations, sites, departments, locations, care_teams, memberships` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-tenancy-organisations` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
