# Liberu Health Laravel + Filament 5: Observations, Vitals, Allergies & Procedures

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/observations-allergies.md) · [Core](../core/observations-allergies.md) · [API](../api/observations-allergies.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `observations, vital_sign_sets, allergies, adverse_reactions, procedures` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-observations-allergies` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
