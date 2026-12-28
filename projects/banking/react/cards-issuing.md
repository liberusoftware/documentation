# Liberu Banking Laravel Inertia 3 + React 19.2: Physical, Virtual & Disposable Cards

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/cards-issuing.md) · [Core](../core/cards-issuing.md) · [API](../api/cards-issuing.md)

## Presentation & Boundary Contract
- **Scope:** Card issuing lifecycle (physical, virtual, single-use disposable), Apple/Google Pay provisioning hooks, freeze/unfreeze, PIN/CVV controls, and velocity/MCC/geo rules.
- **Contract:** Consumes `/api/v1/banking/cards` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
