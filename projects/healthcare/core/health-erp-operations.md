# Liberu Health Core: Liberu Health ERP (Finance, Workforce & Assets)

- **Package identifier:** `module-healthcare-health-erp-operations`
- **Product family:** Liberu Health ERP
- **Feature specification:** [features/health-erp-operations.md](../features/health-erp-operations.md)

## Domain & Persistence Contract
- **Owns:** Healthcare billing/insurer claims, procurement, workforce/rota interfaces, medical-device assets, contracts, and reporting.
- **Tables / entities:** `health_invoices, insurer_claims, purchase_orders, rota_assignments, medical_assets, contracts` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
