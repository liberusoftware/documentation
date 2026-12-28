# Liberu Health Laravel + Filament 5: Encounters, Notes, Diagnoses & Referrals

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/clinical-encounters.md) · [Core](../core/clinical-encounters.md) · [API](../api/clinical-encounters.md)

## Filament 5 Resources, Actions & Safety UX
- **Resources & Tables:** Tenant-scoped Filament Resources and RelationManagers for `encounters, clinical_notes, note_versions, diagnoses, care_plans, referrals` with server-side pagination, masked PHI/confidentiality indicators, and persistent patient/context banners.
- **Actions & Modals:** Clinical/operational mutations execute via Filament Actions delegating to `module-healthcare-clinical-encounters` core actions with confirmation modals and mandatory reason prompts for high-risk or break-glass actions.
- **Authorization & Exports:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); exports enforce consent/confidentiality filters and audit logging.
- **Safety:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
