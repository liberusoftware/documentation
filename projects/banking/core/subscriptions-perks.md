# Liberu Banking Core: Membership Plans, Cashback & Rewards

- **Package identifier:** `module-banking-subscriptions-perks`
- **Category:** Plans & Perks
- **Feature spec:** [features/subscriptions-perks.md](../features/subscriptions-perks.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`membership_plans`:** `id, code (standard|plus|premium|metal|ultra), monthly_fee_minor (int64), currency, free_fx_limit_minor (int64), free_atm_limit_minor (int64), cashback_bps`
- **`customer_subscriptions`:** `id, team_id, customer_id, plan_id (FK), billing_cycle (monthly|annual), status (active|past_due|cancelled), renews_at`
- **`plan_allowances`:** `id, team_id, subscription_id (FK), period_start, period_end, fx_used_minor (int64), atm_used_minor (int64)`
- **`reward_points_ledger`:** `id, team_id, customer_id, delta_points (int64), reason (card_cashback|fx_bonus|redemption), reference_id, created_at`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `PlanSubscribed`, `PlanUpgraded`, `AllowanceQuotaExceeded`, `RewardPointsCredited`.

## Invariants & Authorization
- **Domain Rules:** Server-side allowance metering per billing cycle; points ledger is append-only; syncs billing via `BillingSubscriptionContract`.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
