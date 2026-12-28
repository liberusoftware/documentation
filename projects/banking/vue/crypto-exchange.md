# Liberu Banking Laravel Inertia 3 + Vue 3: Crypto Wallet, Spot Exchange & Staking

- **Host repository:** [`project-banking-laravel-inertia-vue`](https://github.com/liberusoftware/project-banking-laravel-inertia-vue)
- **Specs:** [Feature](../features/crypto-exchange.md) · [Core](../core/crypto-exchange.md) · [API](../api/crypto-exchange.md)

## Presentation & Boundary Contract
- **Scope:** Custodial multi-asset crypto wallets, spot buy/sell/swap execution, limit & recurring DCA orders, staking/yield vaults, cost-basis tax lots, and Travel Rule metadata hooks.
- **Contract:** Consumes `/api/v1/banking/crypto` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
