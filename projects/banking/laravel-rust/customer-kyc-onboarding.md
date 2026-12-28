# Liberu Banking Full-Stack Laravel Rust: Customer Identity, KYC/KYB & Onboarding

- **Host repository:** [`project-banking-laravel-rust`](https://github.com/liberusoftware/project-banking-laravel-rust)
- **Specs:** [Feature](../features/customer-kyc-onboarding.md) · [Core](../core/customer-kyc-onboarding.md) · [API](../api/customer-kyc-onboarding.md)

## Presentation & Boundary Contract
- **Scope:** Personal & business customer profiles, tiered KYC/KYB verification workflows, document & liveness provider hooks, sanctions/PEP screening adapters, and jurisdiction eligibility flags.
- **Contract:** Consumes `/api/v1/banking/onboarding` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
