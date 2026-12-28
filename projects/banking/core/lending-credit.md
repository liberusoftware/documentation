# Liberu Banking Core: Personal Credit, Overdrafts & BNPL

- **Package identifier:** `module-banking-lending-credit`
- **Category:** Credit & Lending
- **Feature spec:** [features/lending-credit.md](../features/lending-credit.md)

## Domain & Persistence Contract
- **Owns:** Creditworthiness adapter hooks, account overdrafts, personal installment loans, Pay-in-3/BNPL plans, APR/interest accrual schedules, and repayment automation.
- **Entities / Tables:** `credit_applications, credit_facilities, overdraft_limits, loan_schedules, bnpl_plans, repayments` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Disburses and collects via `double-entry-ledger`; reports delinquency states to `fraud-aml-compliance`. Deterministic amortization schedules in `int64` minor units; daily interest accrual idempotency; explicit APR/total-cost disclosure before acceptance.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
