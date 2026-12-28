# Liberu Banking Core: Multi-Currency Accounts, IBANs & Vaults

- **Package identifier:** `module-banking-multi-currency-accounts`
- **Category:** Core Banking
- **Feature spec:** [features/multi-currency-accounts.md](../features/multi-currency-accounts.md)

## Domain & Persistence Contract
- **Owns:** Personal, joint, teen/family, and business multi-currency accounts, virtual/local account numbers (IBAN, UK Sort Code, US Routing), Pockets, and interest-bearing Savings Vaults.
- **Entities / Tables:** `currency_accounts, account_routing_details, savings_vaults, vault_rules, account_memberships` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Uses `double-entry-ledger` for all balance state; never mutates balances directly. One currency per account/vault (`ISO-4217`); IBAN/BBAN checksum validation; round-up & recurring vault rules execute idempotently.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
