# Liberu Health Feature: Pharmacy Stock, Batches & Controlled Drugs

- **Product family:** Liberu Pharmacy
- **Domain ownership:** Pharmacy inventory, batch/expiry traceability, controlled-drug registers, balance reconciliation, and cold-chain logs.
- **Canonical entities:** `pharmacy_stock_items, stock_batches, controlled_drug_registers, cd_reconciliations, cold_chain_logs`
- **API & FHIR boundary:** `/api/v1/pharmacy/inventory` · FHIR: `MedicationKnowledge, SupplyDelivery`

## Clinical & Operational Safety Controls
Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/pharmacy-controlled-drugs.md) · [API & FHIR](../api/pharmacy-controlled-drugs.md) · [Filament](../filament/pharmacy-controlled-drugs.md) · [Livewire](../livewire/pharmacy-controlled-drugs.md) · [Inertia React](../react/pharmacy-controlled-drugs.md) · [Inertia Vue](../vue/pharmacy-controlled-drugs.md) · [Laravel Rust](../laravel-rust/pharmacy-controlled-drugs.md) · [Laravel Go](../laravel-go/pharmacy-controlled-drugs.md) · [Next.js](../nextjs/pharmacy-controlled-drugs.md) · [Nuxt](../nuxt/pharmacy-controlled-drugs.md) · [React Native](../react-native/pharmacy-controlled-drugs.md) · [Flutter & Dart](../flutter/pharmacy-controlled-drugs.md)
