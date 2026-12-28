# Liberu Banking Core: Domestic, SEPA, SWIFT & P2P Payments

- **Package identifier:** `module-banking-payments-transfers`
- **Category:** Payments
- **Feature spec:** [features/payments-transfers.md](../features/payments-transfers.md)

## Domain & Persistence Contract
- **Owns:** FPS/ACH/SEPA Instant/SWIFT rail adapters, instant P2P transfers by @handle/phone/QR, standing orders, payment links, bill splitting, and beneficiary books.
- **Entities / Tables:** `payment_transfers, beneficiaries, standing_orders, payment_links, bill_splits, rail_dispatches` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Posts holds/settlements via `double-entry-ledger`; triggers `fraud-aml-compliance` pre-execution screening. Idempotent payment initiation; pre-flight AML/velocity check before rail dispatch; deterministic state machine (`pending -> authorized -> settled | reversed | failed`).
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
