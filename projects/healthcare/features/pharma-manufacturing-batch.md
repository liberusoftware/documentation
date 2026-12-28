# Liberu Health Feature: Pharma Product Master & Batch Genealogy

- **Product family:** Liberu Pharma
- **Domain ownership:** Medicinal product master data, active substances, formulations, manufacturing orders, materials, equipment, and batch genealogy.
- **Canonical entities:** `medicinal_products, formulations, manufacturing_orders, material_lots, batches, batch_genealogy`
- **API & FHIR boundary:** `/api/v1/pharma/manufacturing` · FHIR: `MedicinalProductDefinition, Ingredient`

## Clinical & Operational Safety Controls
Full forward/backward lot traceability; equipment calibration/status checks before batch execution.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/pharma-manufacturing-batch.md) · [API & FHIR](../api/pharma-manufacturing-batch.md) · [Filament](../filament/pharma-manufacturing-batch.md) · [Livewire](../livewire/pharma-manufacturing-batch.md) · [Inertia React](../react/pharma-manufacturing-batch.md) · [Inertia Vue](../vue/pharma-manufacturing-batch.md) · [Laravel Rust](../laravel-rust/pharma-manufacturing-batch.md) · [Laravel Go](../laravel-go/pharma-manufacturing-batch.md) · [Next.js](../nextjs/pharma-manufacturing-batch.md) · [Nuxt](../nuxt/pharma-manufacturing-batch.md) · [React Native](../react-native/pharma-manufacturing-batch.md) · [Flutter & Dart](../flutter/pharma-manufacturing-batch.md)
