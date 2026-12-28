# Liberu Banking Flutter & Dart Mobile/Desktop: Core Double-Entry Ledger & Balances

- **Host repository:** [`project-banking-mobile-flutter`](https://github.com/liberusoftware/project-banking-mobile-flutter)
- **Specs:** [Feature](../features/double-entry-ledger.md) · [Core](../core/double-entry-ledger.md) · [API](../api/double-entry-ledger.md)

## Presentation & Boundary Contract
- **Scope:** Immutable append-only double-entry general & sub-ledger, available vs pending-hold vs settled balances, idempotent journal posting, and end-of-day reconciliation.
- **Contract:** Consumes `/api/v1/banking/ledger` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
