# Liberu Health Feature: Liberu Health ERP (Finance, Workforce & Assets)

- **Product family:** Liberu Health ERP
- **Domain ownership:** Healthcare billing/insurer claims, procurement, workforce/rota interfaces, medical-device assets, contracts, and reporting.
- **Canonical entities:** `health_invoices, insurer_claims, purchase_orders, rota_assignments, medical_assets, contracts`
- **API & FHIR boundary:** `/api/v1/health-erp` · FHIR: `Claim, Coverage, Device, Account`

## Clinical & Operational Safety Controls
Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/health-erp-operations.md) · [API & FHIR](../api/health-erp-operations.md) · [Filament](../filament/health-erp-operations.md) · [Livewire](../livewire/health-erp-operations.md) · [Inertia React](../react/health-erp-operations.md) · [Inertia Vue](../vue/health-erp-operations.md) · [Laravel Rust](../laravel-rust/health-erp-operations.md) · [Laravel Go](../laravel-go/health-erp-operations.md) · [Next.js](../nextjs/health-erp-operations.md) · [Nuxt](../nuxt/health-erp-operations.md) · [React Native](../react-native/health-erp-operations.md) · [Flutter & Dart](../flutter/health-erp-operations.md)
