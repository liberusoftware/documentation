# Liberu Banking Laravel Inertia 3 + React 19.2: Fraud Detection, AML & Regulatory Hooks

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/fraud-aml-compliance.md) · [Core](../core/fraud-aml-compliance.md) · [API](../api/fraud-aml-compliance.md)

## Presentation & Boundary Contract
- **Scope:** Real-time transaction velocity & anomaly scoring, AML/CTF rule engine, sanctions/PEP alert triage, SAR/STR case management, and configurable jurisdiction compliance adapters.
- **Contract:** Consumes `/api/v1/banking/compliance` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
