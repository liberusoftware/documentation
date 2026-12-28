# Liberu Health Laravel + Filament 5: Consent, Legal Basis & Disclosure

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/consent-governance.md) · [Core](../core/consent-governance.md) · [API](../api/consent-governance.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `consent_records, consent_provisions, legal_bases, disclosure_logs, erasure_requests` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-consent-governance` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.
