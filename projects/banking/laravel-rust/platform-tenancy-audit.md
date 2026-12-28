# Liberu Banking Full-Stack Laravel Rust: Multi-Brand Tenancy, Licensing Boundary & Audit

- **Host repository:** [`project-banking-laravel-rust`](https://github.com/liberusoftware/project-banking-laravel-rust)
- **Specs:** [Feature](../features/platform-tenancy-audit.md) · [Core](../core/platform-tenancy-audit.md) · [API](../api/platform-tenancy-audit.md)

## Presentation & Boundary Contract
- **Scope:** White-label/multi-brand fintech tenancy, jurisdiction feature-flag matrix, configurable regulatory & licensing disclaimers, and hash-chained immutable audit logs.
- **Contract:** Consumes `/api/v1/banking/governance` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
