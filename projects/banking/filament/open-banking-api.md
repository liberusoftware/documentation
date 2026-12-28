# Liberu Banking Laravel + Filament 5: Open Banking (PSD2 AIS/PIS) & Webhooks

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/open-banking-api.md) · [Core](../core/open-banking-api.md) · [API](../api/open-banking-api.md)

## Filament 5 Resources, Pages & Actions
- **Resources & RelationManagers:** Scoped to active `team_id` tenant; tables use server-side cursor/indexed queries with masked PII/PAN fields and explicit reveal-with-audit actions.
- **Workflows & Modals:** Operational state transitions (`consent: awaiting_sca -> authorized -> revoked | expired (max 90 days)`) execute via Filament Actions with confirmation modals, reason-for-action inputs, and core `Action` delegation.
- **Widgets & Exports:** Real-time operational metrics and authorization-gated CSV/PDF exports (no unmasked sensitive tokens in exports).
- **Authorization:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); cross-tenant records return `404`.
