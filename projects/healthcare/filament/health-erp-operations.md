# Liberu Health Laravel + Filament 5: Liberu Health ERP (Finance, Workforce & Assets)

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/health-erp-operations.md) · [Core](../core/health-erp-operations.md) · [API](../api/health-erp-operations.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `health_invoices, insurer_claims, purchase_orders, rota_assignments, medical_assets, contracts` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-health-erp-operations` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
