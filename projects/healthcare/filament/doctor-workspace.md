# Liberu Health Laravel + Filament 5: Liberu Doctor Clinician Workspace

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/doctor-workspace.md) · [Core](../core/doctor-workspace.md) · [API](../api/doctor-workspace.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `clinician_worklists, task_queues, result_acknowledgements, clinical_inbox_items` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-doctor-workspace` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
