# Liberu Banking Core: Multi-Currency Accounts, IBANs & Vaults

- **Package identifier:** `module-banking-multi-currency-accounts`
- **Category:** Core Banking
- **Feature spec:** [features/multi-currency-accounts.md](../features/multi-currency-accounts.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`currency_accounts`:** `id (UUIDv7 PK), team_id (indexed 1st), customer_id (FK), currency (ISO-4217), account_kind (personal|joint|teen|business), status (active|frozen|closed), ledger_account_id, version`
- **`account_routing_details`:** `id, team_id, currency_account_id (FK), rail_type (iban|uk_fps|us_ach|swift), iban, sort_code, account_number, routing_number, bic, partner_bank_ref`
- **`savings_vaults`:** `id, team_id, customer_id (FK), currency, name, target_minor (int64), balance_minor (int64), apy_bps (int32), lock_until, status`
- **`vault_rules`:** `id, team_id, vault_id (FK), rule_type (round_up|recurring|salary_split), multiplier, schedule_cron, active`
- **`account_memberships`:** `id, team_id, currency_account_id (FK), user_id, role (owner|joint_holder|guardian|viewer), spend_limit_minor (int64)`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `CurrencyAccountOpened`, `RoutingDetailsProvisioned`, `VaultCreated`, `VaultRuleTriggered`.

## Invariants & Authorization
- **Domain Rules:** Uses `double-entry-ledger` for all balance state; one currency per account/vault (`ISO-4217`); IBAN/BBAN checksum validation; round-up & recurring rules execute idempotently.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
