# Liberu Banking Core: Open Banking (PSD2 AIS/PIS) & Webhooks

- **Package identifier:** `module-banking-open-banking-api`
- **Category:** Open Banking
- **Feature spec:** [features/open-banking-api.md](../features/open-banking-api.md)

## Domain & Persistence Contract
- **Owns:** FAPI/OAuth2 consent management, Account Information Service (AIS) read APIs, Payment Initiation Service (PIS) flows, TPP registry hooks, and signed outbound webhooks.
- **Entities / Tables:** `tpp_clients, open_banking_consents, ais_access_logs, pis_initiations, webhook_subscriptions` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Exposes scoped read/write facades over `multi-currency-accounts` and `payments-transfers` with explicit user consent. 90-day consent expiry & instant revocation; HMAC/mTLS signed webhooks; strict scope minimization.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
