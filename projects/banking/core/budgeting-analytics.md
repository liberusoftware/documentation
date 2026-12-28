# Liberu Banking Core: Spend Analytics, Budgets & Net Worth

- **Package identifier:** `module-banking-budgeting-analytics`
- **Category:** Insights & PFM
- **Feature spec:** [features/budgeting-analytics.md](../features/budgeting-analytics.md)

## Domain & Persistence Contract
- **Owns:** Automated MCC/merchant categorization, monthly category budgets & alerts, recurring subscription detection, cashflow forecasting, and unified fiat + crypto + shares net worth.
- **Entities / Tables:** `spend_categories, category_budgets, merchant_enrichments, recurring_subscriptions, net_worth_snapshots` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Read-only consumer of `double-entry-ledger`, `cards-issuing`, `crypto-exchange`, and `shares-trading` events. Zero write access to ledger tables; tenant-scoped projections only.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
