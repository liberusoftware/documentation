# Liberu Banking Laravel + Filament 5: Spend Analytics, Budgets & Net Worth

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/budgeting-analytics.md) · [Core](../core/budgeting-analytics.md) · [API](../api/budgeting-analytics.md)

## Presentation & Boundary Contract
- **Scope:** Automated MCC/merchant categorization, monthly category budgets & alerts, recurring subscription detection, cashflow forecasting, and unified fiat + crypto + shares net worth.
- **Contract:** Consumes `/api/v1/banking/analytics` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
