# Liberu Banking Laravel Inertia 3 + React 19.2: Multi-Currency Accounts, IBANs & Vaults

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/multi-currency-accounts.md) · [Core](../core/multi-currency-accounts.md) · [API](../api/multi-currency-accounts.md)

## Presentation & Boundary Contract
- **Scope:** Personal, joint, teen/family, and business multi-currency accounts, virtual/local account numbers (IBAN, UK Sort Code, US Routing), Pockets, and interest-bearing Savings Vaults.
- **Contract:** Consumes `/api/v1/banking/accounts` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
