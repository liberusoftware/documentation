# Liberu Banking Core: Membership Plans, Cashback & Rewards

- **Package identifier:** `module-banking-subscriptions-perks`
- **Category:** Plans & Perks
- **Feature spec:** [features/subscriptions-perks.md](../features/subscriptions-perks.md)

## Domain & Persistence Contract
- **Owns:** Tiered personal & business plans (Standard, Plus, Premium, Metal, Ultra), plan fee billing, FX/ATM allowance quotas, cashback/RevPoints earn & burn, and partner perks.
- **Entities / Tables:** `membership_plans, customer_subscriptions, plan_allowances, reward_points_ledger, perk_entitlements` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Integrates with `billing` via `BillingSubscriptionContract` and supplies quota/fee rules to `fx-currency-exchange` & `payments-transfers`. Server-side allowance metering per billing cycle; points ledger is append-only double-entry.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
