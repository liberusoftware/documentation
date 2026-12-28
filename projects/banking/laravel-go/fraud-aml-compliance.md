# Liberu Banking Full-Stack Laravel Go: Fraud Detection, AML & Regulatory Hooks

- **Host repository:** [`project-banking-laravel-go`](https://github.com/liberusoftware/project-banking-laravel-go)
- **Specs:** [Feature](../features/fraud-aml-compliance.md) · [Core](../core/fraud-aml-compliance.md) · [API](../api/fraud-aml-compliance.md)

## Presentation & Boundary Contract
- **Scope:** Real-time transaction velocity & anomaly scoring, AML/CTF rule engine, sanctions/PEP alert triage, SAR/STR case management, and configurable jurisdiction compliance adapters.
- **Contract:** Consumes `/api/v1/banking/compliance` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
