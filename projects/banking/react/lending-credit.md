# Liberu Banking Laravel Inertia 3 + React 19.2: Personal Credit, Overdrafts & BNPL

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/lending-credit.md) · [Core](../core/lending-credit.md) · [API](../api/lending-credit.md)

## Presentation & Boundary Contract
- **Scope:** Creditworthiness adapter hooks, account overdrafts, personal installment loans, Pay-in-3/BNPL plans, APR/interest accrual schedules, and repayment automation.
- **Contract:** Consumes `/api/v1/banking/credit` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
