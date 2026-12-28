# Liberu Banking Laravel Inertia 3 + React 19.2: Spend Analytics, Budgets & Net Worth

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/budgeting-analytics.md) · [Core](../core/budgeting-analytics.md) · [API](../api/budgeting-analytics.md)

## Presentation & Boundary Contract
- **Scope:** Automated MCC/merchant categorization, monthly category budgets & alerts, recurring subscription detection, cashflow forecasting, and unified fiat + crypto + shares net worth.
- **Contract:** Consumes `/api/v1/banking/analytics` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
