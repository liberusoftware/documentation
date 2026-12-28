# Liberu Health Feature: Laboratory Analytics, QC & Result Escalation

- **Product family:** Liberu Laboratory
- **Domain ownership:** Analytical worklists, instrument interfaces, quality control, result validation, critical-result escalation, and reports.
- **Canonical entities:** `lab_worklists, qc_runs, lab_results, result_components, critical_escalations, lab_reports`
- **API & FHIR boundary:** `/api/v1/laboratory/results` · FHIR: `DiagnosticReport, Observation`

## Clinical & Operational Safety Controls
Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/laboratory-analytics-results.md) · [API & FHIR](../api/laboratory-analytics-results.md) · [Filament](../filament/laboratory-analytics-results.md) · [Livewire](../livewire/laboratory-analytics-results.md) · [Inertia React](../react/laboratory-analytics-results.md) · [Inertia Vue](../vue/laboratory-analytics-results.md) · [Laravel Rust](../laravel-rust/laboratory-analytics-results.md) · [Laravel Go](../laravel-go/laboratory-analytics-results.md) · [Next.js](../nextjs/laboratory-analytics-results.md) · [Nuxt](../nuxt/laboratory-analytics-results.md) · [React Native](../react-native/laboratory-analytics-results.md) · [Flutter & Dart](../flutter/laboratory-analytics-results.md)
