# Liberu Health Core: Pharma Product Master & Batch Genealogy

- **Package identifier:** `module-healthcare-pharma-manufacturing-batch`
- **Product family:** Liberu Pharma
- **Feature specification:** [features/pharma-manufacturing-batch.md](../features/pharma-manufacturing-batch.md)

## Domain & Persistence Contract
- **Owns:** Medicinal product master data, active substances, formulations, manufacturing orders, materials, equipment, and batch genealogy.
- **Tables / entities:** `medicinal_products, formulations, manufacturing_orders, material_lots, batches, batch_genealogy` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Full forward/backward lot traceability; equipment calibration/status checks before batch execution.
