# Liberu Banking Core: Fraud Detection, AML & Regulatory Hooks

- **Package identifier:** `module-banking-fraud-aml-compliance`
- **Category:** Risk & Compliance
- **Feature spec:** [features/fraud-aml-compliance.md](../features/fraud-aml-compliance.md)

## Domain & Persistence Contract
- **Owns:** Real-time transaction velocity & anomaly scoring, AML/CTF rule engine, sanctions/PEP alert triage, SAR/STR case management, and configurable jurisdiction compliance adapters.
- **Entities / Tables:** `risk_rules, fraud_alerts, aml_cases, compliance_holds, sar_reports, audit_decisions` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Evaluates synchronous pre-flight checks for `payments-transfers`, `cards-issuing`, `crypto-exchange`, and `shares-trading`. Fail-closed on high-risk holds; immutable case decision trail; technology-only provider hooks (production operators supply licensed compliance registrations).
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
