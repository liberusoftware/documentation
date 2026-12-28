# Liberu Health Feature: Hospital ADT, Wards & Bed Management

- **Product family:** Liberu Hospital
- **Domain ownership:** Inpatient admissions, discharges, inter-ward transfers, ward capacity, bed allocation, and discharge planning.
- **Canonical entities:** `admissions, transfers, discharges, wards, beds, bed_allocations`
- **API & FHIR boundary:** `/api/v1/hospital/adt` · FHIR: `Encounter (inpatient), Location (ward/bed)`

## Clinical & Operational Safety Controls
Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/hospital-adt.md) · [API & FHIR](../api/hospital-adt.md) · [Filament](../filament/hospital-adt.md) · [Livewire](../livewire/hospital-adt.md) · [Inertia React](../react/hospital-adt.md) · [Inertia Vue](../vue/hospital-adt.md) · [Laravel Rust](../laravel-rust/hospital-adt.md) · [Laravel Go](../laravel-go/hospital-adt.md) · [Next.js](../nextjs/hospital-adt.md) · [Nuxt](../nuxt/hospital-adt.md) · [React Native](../react-native/hospital-adt.md) · [Flutter & Dart](../flutter/hospital-adt.md)
