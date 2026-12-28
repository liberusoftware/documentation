# Liberu Banking Laravel + Filament 5: Membership Plans, Cashback & Rewards

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/subscriptions-perks.md) · [Core](../core/subscriptions-perks.md) · [API](../api/subscriptions-perks.md)

## Presentation & Boundary Contract
- **Scope:** Tiered personal & business plans (Standard, Plus, Premium, Metal, Ultra), plan fee billing, FX/ATM allowance quotas, cashback/RevPoints earn & burn, and partner perks.
- **Contract:** Consumes `/api/v1/banking/plans` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
