# Liberu Banking Laravel Inertia 3 + React 19.2: Core Double-Entry Ledger & Balances

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/double-entry-ledger.md) · [Core](../core/double-entry-ledger.md) · [API](../api/double-entry-ledger.md)

## Presentation & Boundary Contract
- **Scope:** Immutable append-only double-entry general & sub-ledger, available vs pending-hold vs settled balances, idempotent journal posting, and end-of-day reconciliation.
- **Contract:** Consumes `/api/v1/banking/ledger` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
