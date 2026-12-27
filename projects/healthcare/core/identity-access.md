# Liberu Health Core: Identity & Access Governance

- **Package identifier:** `module-healthcare-identity-access`
- **Product family:** Shared Foundation
- **Feature specification:** [features/identity-access.md](../features/identity-access.md)

## Domain & Persistence Contract
- **Owns:** Workforce & patient authentication, MFA, OIDC/OAuth2, RBAC+ABAC policy evaluation, step-up auth, and time-limited break-glass access.
- **Tables / entities:** `users, sessions, mfa_factors, abac_policies, break_glass_events, access_reviews` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Mandatory MFA for workforce; break-glass requires explicit reason, bounded duration, immediate alert, and retrospective CSO/IG review.
