# Liberu Banking — Architecture & Domain Boundaries

## Modular Monolith & Bounded Contexts
Each of the 15 banking modules owns its PostgreSQL tables, migrations, domain invariants, policies, actions, queries, and transactional outbox events. Multi-brand/white-label tenancy uses `team_id` / `tenant_id` with fail-closed server-side resolution and `404` cross-tenant concealment.

## Financial & Ledger Integrity
- **Double-Entry Source of Truth:** All fiat, crypto, and brokerage cash movements settle through `double-entry-ledger` (`LedgerPostingContract`) where `sum(debits) == sum(credits)` per currency/asset.
- **Integer Minor/Atomic Units:** Use `int64` minor units + `ISO-4217` currency for fiat (e.g., cents/pence) and fixed-scale atomic units (`10^-8` / satoshis) for crypto and fractional shares—never floating-point arithmetic.
- **Idempotency & Concurrency:** Require `Idempotency-Key` on all payment, FX, card, crypto, and trade mutations; enforce optimistic concurrency (`version` / `ETag` + `If-Match`) and serializable/row-locked balance reservations.
- **Security & Tokenization:** Never store raw card PAN/CVV, private crypto keys, or unencrypted KYC documents in SQL tables; use tokenized vault/MPC references and encrypted object storage.
