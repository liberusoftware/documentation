# Liberu Banking Full-Stack Laravel Rust: Business Banking, Expenses & Treasury

- **Host repository:** [`project-banking-laravel-rust`](https://github.com/liberusoftware/project-banking-laravel-rust)
- **Specs:** [Feature](../features/business-banking.md) · [Core](../core/business-banking.md) · [API](../api/business-banking.md)

## Presentation & Boundary Contract
- **Scope:** Multi-user business accounts, dual-control payment approvals, corporate team cards, receipt OCR/expense categorization, bulk CSV/API payouts, and merchant payment links.
- **Contract:** Consumes `/api/v1/banking/business` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
