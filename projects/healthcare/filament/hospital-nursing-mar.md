# Liberu Health Laravel + Filament 5: Nursing Observations & eMAR

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/hospital-nursing-mar.md) · [Core](../core/hospital-nursing-mar.md) · [API](../api/hospital-nursing-mar.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `nursing_observations, early_warning_scores, medication_administrations, mar_schedules` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-hospital-nursing-mar` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
