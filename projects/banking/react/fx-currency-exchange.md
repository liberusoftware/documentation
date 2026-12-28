# Liberu Banking Laravel Inertia 3 + React 19.2: Real-Time FX & Multi-Currency Exchange

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/fx-currency-exchange.md) · [Core](../core/fx-currency-exchange.md) · [API](../api/fx-currency-exchange.md)

## Presentation & Boundary Contract
- **Scope:** Real-time FX rate feeds, quote locking with TTL, interbank-style conversion, plan-based fee/markup tiers, weekend FX surcharges, and auto-convert limit/stop orders.
- **Contract:** Consumes `/api/v1/banking/fx` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
