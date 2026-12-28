# Liberu Banking Core: Business Banking, Expenses & Treasury

- **Package identifier:** `module-banking-business-banking`
- **Category:** Business Banking
- **Feature spec:** [features/business-banking.md](../features/business-banking.md)

## Domain & Persistence Contract
- **Owns:** Multi-user business accounts, dual-control payment approvals, corporate team cards, receipt OCR/expense categorization, bulk CSV/API payouts, and merchant payment links.
- **Entities / Tables:** `business_profiles, approval_policies, approval_requests, team_expenses, bulk_payout_batches, merchant_links` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Bridges to Liberu Accounting via `AccountingJournalContract` and Billing via `BillingInvoiceContract`. Maker-checker dual approval enforced server-side above configurable thresholds; strict role & spend-limit isolation per team member.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
