# Liberu Banking Core: Domestic, SEPA, SWIFT & P2P Payments

- **Package identifier:** `module-banking-payments-transfers`
- **Category:** Payments
- **Feature spec:** [features/payments-transfers.md](../features/payments-transfers.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`payment_transfers`:** `id, team_id, source_account_id (FK), beneficiary_id (FK), rail (p2p|fps|ach|sepa|swift), amount_minor (int64), currency, fee_minor (int64), status (pending|compliance_hold|authorized|settled|reversed|failed), idempotency_key, version`
- **`beneficiaries`:** `id, team_id, customer_id, name, rail, routing_payload (jsonb), is_trusted, verified_at`
- **`standing_orders`:** `id, team_id, source_account_id, beneficiary_id, amount_minor (int64), currency, cron_expr, next_run_at, status`
- **`payment_links`:** `id, team_id, account_id, slug, amount_minor (int64), currency, expires_at, status (active|paid|expired)`
- **`rail_dispatches`:** `id, team_id, transfer_id (FK), partner_rail, external_ref, iso20022_msg_id, dispatched_at, ack_status`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `PaymentInitiated`, `PaymentComplianceCleared`, `PaymentDispatched`, `PaymentSettled`, `PaymentReversed`.

## Invariants & Authorization
- **Domain Rules:** Idempotent payment initiation; pre-flight `fraud-aml-compliance` check before rail dispatch; ledger hold placed atomically before external call.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
