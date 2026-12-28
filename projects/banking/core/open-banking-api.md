# Liberu Banking Core: Open Banking (PSD2 AIS/PIS) & Webhooks

- **Package identifier:** `module-banking-open-banking-api`
- **Category:** Open Banking
- **Feature spec:** [features/open-banking-api.md](../features/open-banking-api.md)

## PostgreSQL Schema & Persistence Contract
All tables use UUIDv7/ULID primary keys, `team_id` indexed first with PostgreSQL Row-Level Security (RLS), and optimistic concurrency (`version` column):
- **`tpp_clients`:** `id, tpp_name, eidas_qwac_thumbprint, roles (AIS|PIS|CBPII), redirect_uris (jsonb), status (active|suspended)`
- **`open_banking_consents`:** `id, team_id, customer_id, tpp_client_id (FK), scopes (jsonb), status (awaiting_sca|authorized|revoked|expired), expires_at`
- **`pis_initiations`:** `id, team_id, consent_id (FK), payment_transfer_id, idempotency_key, status`
- **`webhook_subscriptions`:** `id, team_id, target_url, signing_secret_ref, event_types (jsonb), status`

## Actions, Queries & Outbox Events
- **Write Actions:** Explicit transactional command classes wrapping `DB::transaction(...)` with `Idempotency-Key` deduplication and row-level/optimistic locking.
- **Read Queries:** Cursor-paginated read projections returning typed DTOs (never leaking raw Eloquent models across module boundaries).
- **Outbox Events:** Post-commit transactional outbox emits `OpenBankingConsentAuthorized`, `OpenBankingConsentRevoked`, `PisPaymentInitiated`.

## Invariants & Authorization
- **Domain Rules:** 90-day consent expiry & instant revocation; HMAC/mTLS signed webhooks; strict scope minimization.
- **Policy Enforcement:** Server-side RBAC + `team_id` scoping; cross-tenant lookups return `404`.
- **Verification:** Pest 5 unit tests, two-tenant `404` concealment tests, concurrency (`409`/`412`) tests, and architecture tests forbidding cross-module table writes.
