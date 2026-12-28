# Liberu Banking Core: Physical, Virtual & Disposable Cards

- **Package identifier:** `module-banking-cards-issuing`
- **Category:** Cards
- **Feature spec:** [features/cards-issuing.md](../features/cards-issuing.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`issued_cards`:** `id, team_id, account_id (FK), card_type (physical|virtual|disposable), processor_token, last4, exp_month, exp_year, status (ordered|active|frozen|terminated), version`
- **`card_controls`:** `id, team_id, card_id (FK), monthly_limit_minor (int64), single_tx_limit_minor (int64), allow_atm, allow_online, allow_contactless, blocked_mccs (jsonb), allowed_countries (jsonb)`
- **`card_authorizations`:** `id, team_id, card_id (FK), processor_auth_id, merchant_name, mcc, amount_minor (int64), billing_minor (int64), billing_currency, decision (approved|declined), ledger_hold_id`
- **`wallet_tokens`:** `id, team_id, card_id (FK), wallet_provider (apple_pay|google_pay), device_id, token_ref, status`
- **`card_shipments`:** `id, team_id, card_id (FK), carrier, tracking_ref, status, dispatched_at`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `CardIssued`, `CardFrozen`, `CardAuthorizationApproved`, `CardAuthorizationDeclined`, `DisposableCardRotated`.

## Invariants & Authorization
- **Domain Rules:** Single-use disposable cards auto-rotate immediately after first clearing; raw PAN/CVV never stored in SQL (tokenized vault references only).
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
