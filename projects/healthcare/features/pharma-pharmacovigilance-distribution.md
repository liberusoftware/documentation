# Liberu Health Feature: Pharmacovigilance, Recalls & GDP Distribution

- **Product family:** Liberu Pharma
- **Domain ownership:** Safety signals, adverse-event case processing, product recalls, serialisation, GDP distribution, and cold-chain monitoring.
- **Canonical entities:** `safety_signals, pv_cases, recall_notices, serialised_units, distribution_shipments, cold_chain_excursions`
- **API & FHIR boundary:** `/api/v1/pharma/pharmacovigilance` · FHIR: `AdverseEvent, SupplyDelivery`

## Clinical & Operational Safety Controls
Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/pharma-pharmacovigilance-distribution.md) · [API & FHIR](../api/pharma-pharmacovigilance-distribution.md) · [Filament](../filament/pharma-pharmacovigilance-distribution.md) · [Livewire](../livewire/pharma-pharmacovigilance-distribution.md) · [Inertia React](../react/pharma-pharmacovigilance-distribution.md) · [Inertia Vue](../vue/pharma-pharmacovigilance-distribution.md) · [Laravel Rust](../laravel-rust/pharma-pharmacovigilance-distribution.md) · [Laravel Go](../laravel-go/pharma-pharmacovigilance-distribution.md) · [Next.js](../nextjs/pharma-pharmacovigilance-distribution.md) · [Nuxt](../nuxt/pharma-pharmacovigilance-distribution.md) · [React Native](../react-native/pharma-pharmacovigilance-distribution.md) · [Flutter & Dart](../flutter/pharma-pharmacovigilance-distribution.md)
