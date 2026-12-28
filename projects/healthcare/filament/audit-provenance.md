# Liberu Health Laravel + Filament 5: Audit, Provenance & Record Signing

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/audit-provenance.md) · [Core](../core/audit-provenance.md) · [API](../api/audit-provenance.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `audit_events, provenance_records, record_signatures, amendment_history, retention_policies` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-audit-provenance` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
