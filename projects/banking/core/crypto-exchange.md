# Liberu Banking Core: Crypto Wallet, Spot Exchange & Staking

- **Package identifier:** `module-banking-crypto-exchange`
- **Category:** Crypto & Digital Assets
- **Feature spec:** [features/crypto-exchange.md](../features/crypto-exchange.md)

## Domain & Persistence Contract
- **Owns:** Custodial multi-asset crypto wallets, spot buy/sell/swap execution, limit & recurring DCA orders, staking/yield vaults, cost-basis tax lots, and Travel Rule metadata hooks.
- **Entities / Tables:** `crypto_wallets, crypto_orders, crypto_trades, staking_positions, crypto_tax_lots, travel_rule_payloads` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Settles fiat leg via `double-entry-ledger` and delegates custody/signing to pluggable MPC/custodian adapters. Atomic integer satoshi/wei/lamport units (`int64` / `numeric` fixed-scale); no negative wallet balances; explicit risk-disclosure acknowledgment per jurisdiction.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
