# Liberu Banking Laravel + Filament 5: Crypto Wallet, Spot Exchange & Staking

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/crypto-exchange.md) · [Core](../core/crypto-exchange.md) · [API](../api/crypto-exchange.md)

## Filament 5 Resources, Pages & Actions
- **Resources & RelationManagers:** Scoped to active `team_id` tenant; tables use server-side cursor/indexed queries with masked PII/PAN fields and explicit reveal-with-audit actions.
- **Workflows & Modals:** Operational state transitions (`order: pending -> reserved -> filled | partially_filled | cancelled | rejected`) execute via Filament Actions with confirmation modals, reason-for-action inputs, and core `Action` delegation.
- **Widgets & Exports:** Real-time operational metrics and authorization-gated CSV/PDF exports (no unmasked sensitive tokens in exports).
- **Authorization:** Filament Shield + Laravel Policies (`viewAny`, `create`, `update`, `delete`); cross-tenant records return `404`.
