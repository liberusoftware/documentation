# Liberu Health Core: Pharmacy Stock, Batches & Controlled Drugs

- **Package identifier:** `module-healthcare-pharmacy-controlled-drugs`
- **Product family:** Liberu Pharmacy
- **Feature specification:** [features/pharmacy-controlled-drugs.md](../features/pharmacy-controlled-drugs.md)

## Domain & Persistence Contract
- **Owns:** Pharmacy inventory, batch/expiry traceability, controlled-drug registers, balance reconciliation, and cold-chain logs.
- **Tables / entities:** `pharmacy_stock_items, stock_batches, controlled_drug_registers, cd_reconciliations, cold_chain_logs` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.
