# Liberu Banking Full-Stack Laravel Rust: Domestic, SEPA, SWIFT & P2P Payments

- **Host repository:** [`project-banking-laravel-rust`](https://github.com/liberusoftware/project-banking-laravel-rust)
- **Specs:** [Feature](../features/payments-transfers.md) · [Core](../core/payments-transfers.md) · [API](../api/payments-transfers.md)

## Presentation & Boundary Contract
- **Scope:** FPS/ACH/SEPA Instant/SWIFT rail adapters, instant P2P transfers by @handle/phone/QR, standing orders, payment links, bill splitting, and beneficiary books.
- **Contract:** Consumes `/api/v1/banking/payments` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
