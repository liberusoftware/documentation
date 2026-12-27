# Liberu Health Core: Consent, Legal Basis & Disclosure

- **Package identifier:** `module-healthcare-consent-governance`
- **Product family:** Shared Foundation
- **Feature specification:** [features/consent-governance.md](../features/consent-governance.md)

## Domain & Persistence Contract
- **Owns:** Patient consent records, UK GDPR Article 6/9 legal bases, confidentiality flags, disclosure logs, and data-subject rights.
- **Tables / entities:** `consent_records, consent_provisions, legal_bases, disclosure_logs, erasure_requests` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.
