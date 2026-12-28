# Liberu Health Feature: Laboratory Orders & Specimen Chain of Custody

- **Product family:** Liberu Laboratory
- **Domain ownership:** Investigation order intake, priority routing, specimen collection, labelling, chain of custody, and accessioning.
- **Canonical entities:** `lab_orders, specimens, specimen_containers, custody_events, accession_records`
- **API & FHIR boundary:** `/api/v1/laboratory/orders` · FHIR: `ServiceRequest, Specimen`

## Clinical & Operational Safety Controls
Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/laboratory-orders-specimens.md) · [API & FHIR](../api/laboratory-orders-specimens.md) · [Filament](../filament/laboratory-orders-specimens.md) · [Livewire](../livewire/laboratory-orders-specimens.md) · [Inertia React](../react/laboratory-orders-specimens.md) · [Inertia Vue](../vue/laboratory-orders-specimens.md) · [Laravel Rust](../laravel-rust/laboratory-orders-specimens.md) · [Laravel Go](../laravel-go/laboratory-orders-specimens.md) · [Next.js](../nextjs/laboratory-orders-specimens.md) · [Nuxt](../nuxt/laboratory-orders-specimens.md) · [React Native](../react-native/laboratory-orders-specimens.md) · [Flutter & Dart](../flutter/laboratory-orders-specimens.md)
