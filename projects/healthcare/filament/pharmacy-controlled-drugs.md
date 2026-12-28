# Liberu Health Laravel + Filament 5: Pharmacy Stock, Batches & Controlled Drugs

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/pharmacy-controlled-drugs.md) · [Core](../core/pharmacy-controlled-drugs.md) · [API](../api/pharmacy-controlled-drugs.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `pharmacy_stock_items, stock_batches, controlled_drug_registers, cd_reconciliations, cold_chain_logs` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-pharmacy-controlled-drugs` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.
