# Liberu Banking Laravel + Filament 5: Customer Identity, KYC/KYB & Onboarding

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/customer-kyc-onboarding.md) · [Core](../core/customer-kyc-onboarding.md) · [API](../api/customer-kyc-onboarding.md)

## Filament 5 Resources, Pages & Actions
- **Resources & RelationManagers:** Scoped to active `team_id` tenant; tables use server-side cursor/indexed queries with masked PII/PAN fields and explicit reveal-with-audit actions.
- **Workflows & Modals:** Operational state transitions (`unverified -> documents_submitted -> provider_pending -> manual_review -> verified | rejected | restricted`) execute via Filament Actions with confirmation modals, reason-for-action inputs, and core `Action` delegation.
- **Widgets & Exports:** Real-time operational metrics and authorization-gated CSV/PDF exports (no unmasked sensitive tokens in exports).
- **Authorization:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); cross-tenant records return `404`.
