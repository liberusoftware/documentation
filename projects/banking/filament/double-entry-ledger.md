# Liberu Banking Laravel + Filament 5: Core Double-Entry Ledger & Balances

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/double-entry-ledger.md) · [Core](../core/double-entry-ledger.md) · [API](../api/double-entry-ledger.md)

## Filament 5 Resources, Pages & Actions
- **Resources & RelationManagers:** Scoped to active `team_id` tenant; tables use server-side cursor/indexed queries with masked PII/PAN fields and explicit reveal-with-audit actions.
- **Workflows & Modals:** Operational state transitions (`hold_active -> captured | released | expired; journal: immutable append-only`) execute via Filament Actions with confirmation modals, reason-for-action inputs, and core `Action` delegation.
- **Widgets & Exports:** Real-time operational metrics and authorization-gated CSV/PDF exports (no unmasked sensitive tokens in exports).
- **Authorization:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); cross-tenant records return `404`.
