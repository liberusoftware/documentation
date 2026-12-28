# Liberu Health Laravel + Filament 5: Laboratory Orders & Specimen Chain of Custody

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/laboratory-orders-specimens.md) · [Core](../core/laboratory-orders-specimens.md) · [API](../api/laboratory-orders-specimens.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `lab_orders, specimens, specimen_containers, custody_events, accession_records` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-laboratory-orders-specimens` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
