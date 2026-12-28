# Liberu Health Laravel + Filament 5: Pharma Product Master & Batch Genealogy

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/pharma-manufacturing-batch.md) · [Core](../core/pharma-manufacturing-batch.md) · [API](../api/pharma-manufacturing-batch.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `medicinal_products, formulations, manufacturing_orders, material_lots, batches, batch_genealogy` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-pharma-manufacturing-batch` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Full forward/backward lot traceability; equipment calibration/status checks before batch execution.
