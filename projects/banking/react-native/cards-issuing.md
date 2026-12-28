# Liberu Banking React Native + Expo: Physical, Virtual & Disposable Cards

- **Host repository:** [`project-banking-mobile-react`](https://github.com/liberusoftware/project-banking-mobile-react)
- **Specs:** [Feature](../features/cards-issuing.md) · [Core](../core/cards-issuing.md) · [API](../api/cards-issuing.md)

## Presentation & Boundary Contract
- **Scope:** Card issuing lifecycle (physical, virtual, single-use disposable), Apple/Google Pay provisioning hooks, freeze/unfreeze, PIN/CVV controls, and velocity/MCC/geo rules.
- **Contract:** Consumes `/api/v1/banking/cards` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
