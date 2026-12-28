# Liberu Banking Laravel Inertia 3 + React 19.2: Open Banking (PSD2 AIS/PIS) & Webhooks

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/open-banking-api.md) · [Core](../core/open-banking-api.md) · [API](../api/open-banking-api.md)

## Presentation & Boundary Contract
- **Scope:** FAPI/OAuth2 consent management, Account Information Service (AIS) read APIs, Payment Initiation Service (PIS) flows, TPP registry hooks, and signed outbound webhooks.
- **Contract:** Consumes `/api/v1/banking/open-banking` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
