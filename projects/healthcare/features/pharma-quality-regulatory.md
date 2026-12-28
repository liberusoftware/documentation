# Liberu Health Feature: Pharma QMS, Deviations, CAPA & Submissions

- **Product family:** Liberu Pharma
- **Domain ownership:** In-process controls, deviations, CAPA, change control, QP quality release, stability studies, and regulatory submissions.
- **Canonical entities:** `in_process_controls, deviations, capas, change_controls, quality_releases, stability_studies`
- **API & FHIR boundary:** `/api/v1/pharma/quality` · FHIR: `RegulatedAuthorization, Task`

## Clinical & Operational Safety Controls
GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/pharma-quality-regulatory.md) · [API & FHIR](../api/pharma-quality-regulatory.md) · [Filament](../filament/pharma-quality-regulatory.md) · [Livewire](../livewire/pharma-quality-regulatory.md) · [Inertia React](../react/pharma-quality-regulatory.md) · [Inertia Vue](../vue/pharma-quality-regulatory.md) · [Laravel Rust](../laravel-rust/pharma-quality-regulatory.md) · [Laravel Go](../laravel-go/pharma-quality-regulatory.md) · [Next.js](../nextjs/pharma-quality-regulatory.md) · [Nuxt](../nuxt/pharma-quality-regulatory.md) · [React Native](../react-native/pharma-quality-regulatory.md) · [Flutter & Dart](../flutter/pharma-quality-regulatory.md)
