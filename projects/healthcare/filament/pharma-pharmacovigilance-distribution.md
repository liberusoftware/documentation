# Liberu Health Laravel + Filament 5: Pharmacovigilance, Recalls & GDP Distribution

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/pharma-pharmacovigilance-distribution.md) · [Core](../core/pharma-pharmacovigilance-distribution.md) · [API](../api/pharma-pharmacovigilance-distribution.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `safety_signals, pv_cases, recall_notices, serialised_units, distribution_shipments, cold_chain_excursions` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-pharma-pharmacovigilance-distribution` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.
