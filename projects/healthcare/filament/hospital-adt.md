# Liberu Health Laravel + Filament 5: Hospital ADT, Wards & Bed Management

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/hospital-adt.md) · [Core](../core/hospital-adt.md) · [API](../api/hospital-adt.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `admissions, transfers, discharges, wards, beds, bed_allocations` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-hospital-adt` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
