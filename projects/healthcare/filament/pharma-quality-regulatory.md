# Liberu Health Laravel + Filament 5: Pharma QMS, Deviations, CAPA & Submissions

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/pharma-quality-regulatory.md) · [Core](../core/pharma-quality-regulatory.md) · [API](../api/pharma-quality-regulatory.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `in_process_controls, deviations, capas, change_controls, quality_releases, stability_studies` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-pharma-quality-regulatory` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
