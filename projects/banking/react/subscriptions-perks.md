# Liberu Banking Laravel Inertia 3 + React 19.2: Membership Plans, Cashback & Rewards

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/subscriptions-perks.md) · [Core](../core/subscriptions-perks.md) · [API](../api/subscriptions-perks.md)

## Presentation & Boundary Contract
- **Scope:** Tiered personal & business plans (Standard, Plus, Premium, Metal, Ultra), plan fee billing, FX/ATM allowance quotas, cashback/RevPoints earn & burn, and partner perks.
- **Contract:** Consumes `/api/v1/banking/plans` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
