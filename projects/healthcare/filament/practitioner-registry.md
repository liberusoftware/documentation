# Liberu Health Laravel + Filament 5: Practitioner Registry & Registrations

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/practitioner-registry.md) · [Core](../core/practitioner-registry.md) · [API](../api/practitioner-registry.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `practitioners, practitioner_registrations, qualifications, practitioner_affiliations` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-practitioner-registry` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.
