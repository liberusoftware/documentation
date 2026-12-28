# Liberu Banking Core: Core Double-Entry Ledger & Balances

- **Package identifier:** `module-banking-double-entry-ledger`
- **Category:** Core Banking
- **Feature spec:** [features/double-entry-ledger.md](../features/double-entry-ledger.md)

## Domain & Persistence Contract
- **Owns:** Immutable append-only double-entry general & sub-ledger, available vs pending-hold vs settled balances, idempotent journal posting, and end-of-day reconciliation.
- **Entities / Tables:** `ledger_accounts, ledger_journals, ledger_entries, balance_holds, reconciliation_batches` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Authoritative system of record for all fiat, crypto, and brokerage cash movements via `LedgerPostingContract`. Every journal sums to zero per currency/asset (`sum(debits) == sum(credits)`); `int64` minor/atomic units only; `Idempotency-Key` required on all postings.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
