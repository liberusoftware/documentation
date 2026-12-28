# Liberu Banking Core: Multi-Brand Tenancy, Licensing Boundary & Audit

- **Package identifier:** `module-banking-platform-tenancy-audit`
- **Category:** Governance
- **Feature spec:** [features/platform-tenancy-audit.md](../features/platform-tenancy-audit.md)

## Domain & Persistence Contract
- **Owns:** White-label/multi-brand fintech tenancy, jurisdiction feature-flag matrix, configurable regulatory & licensing disclaimers, and hash-chained immutable audit logs.
- **Entities / Tables:** `banking_tenants, jurisdiction_configs, regulatory_disclaimers, immutable_audit_logs, feature_gates` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Wraps `audit` and `organizations-teams` with banking-grade tamper-evident hash chaining. `team_id` / `tenant_id` indexed first on every table; cross-tenant lookups return `404`; append-only audit log.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
