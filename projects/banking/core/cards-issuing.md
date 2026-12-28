# Liberu Banking Core: Physical, Virtual & Disposable Cards

- **Package identifier:** `module-banking-cards-issuing`
- **Category:** Cards
- **Feature spec:** [features/cards-issuing.md](../features/cards-issuing.md)

## Domain & Persistence Contract
- **Owns:** Card issuing lifecycle (physical, virtual, single-use disposable), Apple/Google Pay provisioning hooks, freeze/unfreeze, PIN/CVV controls, and velocity/MCC/geo rules.
- **Entities / Tables:** `issued_cards, card_controls, card_authorizations, wallet_tokens, card_shipments` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Bridges card-processor webhook authorizations to `double-entry-ledger` holds and `fraud-aml-compliance` scoring. Single-use disposable cards auto-rotate immediately after first clearing; PAN/CVV never stored in plaintext (tokenized vault references only).
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
