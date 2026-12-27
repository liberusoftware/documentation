# Liberu Music Label Core: Label Imprints, Tenancy & Audit Governance

- **Package identifier:** `module-music-label-label-governance-audit`
- **Category:** Governance
- **Feature spec:** [features/label-governance-audit.md](../features/label-governance-audit.md)

## Domain & Persistence Contract
- **Owns:** Multi-imprint tenant isolation, rights-change audit trails, financial payout approvals, and compliance exports.
- **Entities / Tables:** `imprints, label_memberships, rights_audit_events, payout_approvals` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
