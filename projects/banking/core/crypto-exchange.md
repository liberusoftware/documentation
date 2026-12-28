# Liberu Banking Core: Crypto Wallet, Spot Exchange & Staking

- **Package identifier:** `module-banking-crypto-exchange`
- **Category:** Crypto & Digital Assets
- **Feature spec:** [features/crypto-exchange.md](../features/crypto-exchange.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`crypto_wallets`:** `id, team_id, customer_id, asset_symbol (BTC|ETH|SOL|USDC), network, custody_vault_ref, deposit_address, ledger_account_id, status`
- **`crypto_orders`:** `id, team_id, customer_id, side (buy|sell|swap), order_type (market|limit|dca), base_asset, quote_currency, quantity_atomic (int64), limit_price_scaled (int64), status, idempotency_key`
- **`crypto_trades`:** `id, team_id, order_id (FK), executed_qty_atomic (int64), execution_price_scaled (int64), fee_minor (int64), venue_ref, settled_at`
- **`staking_positions`:** `id, team_id, wallet_id (FK), asset_symbol, staked_atomic (int64), apy_bps, lock_period_days, status (active|unstaking|completed)`
- **`crypto_tax_lots`:** `id, team_id, wallet_id (FK), acquired_at, qty_remaining_atomic (int64), cost_basis_minor (int64), currency`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `CryptoOrderPlaced`, `CryptoTradeSettled`, `CryptoStakingStarted`, `TravelRulePayloadAttached`.

## Invariants & Authorization
- **Domain Rules:** Atomic integer satoshi/wei/lamport units (`int64` fixed-scale); no negative balances; explicit jurisdiction risk disclosure required before first trade.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
