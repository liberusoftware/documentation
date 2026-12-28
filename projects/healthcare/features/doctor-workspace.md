# Liberu Health Feature: Liberu Doctor Clinician Workspace

- **Product family:** Liberu Doctor
- **Domain ownership:** Clinician task queues, consultation cockpit, prescribing & investigation shortcuts, results inbox, and referral tracking.
- **Canonical entities:** `clinician_worklists, task_queues, result_acknowledgements, clinical_inbox_items`
- **API & FHIR boundary:** `/api/v1/doctor-workspace` · FHIR: `Task, Communication, DiagnosticReport`

## Clinical & Operational Safety Controls
Persistent active-patient context guard; track acknowledgement of abnormal/critical results.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/doctor-workspace.md) · [API & FHIR](../api/doctor-workspace.md) · [Filament](../filament/doctor-workspace.md) · [Livewire](../livewire/doctor-workspace.md) · [Inertia React](../react/doctor-workspace.md) · [Inertia Vue](../vue/doctor-workspace.md) · [Laravel Rust](../laravel-rust/doctor-workspace.md) · [Laravel Go](../laravel-go/doctor-workspace.md) · [Next.js](../nextjs/doctor-workspace.md) · [Nuxt](../nuxt/doctor-workspace.md) · [React Native](../react-native/doctor-workspace.md) · [Flutter & Dart](../flutter/doctor-workspace.md)
