# Liberu Health Feature: Medication Catalogue & Prescribing

- **Product family:** Liberu Clinical
- **Domain ownership:** dm+d medication catalogue, prescribing decisions, prescription requests, reconciliation, and interaction/allergy checks.
- **Canonical entities:** `medication_products, medication_requests, prescription_items, medication_statements, reconciliations`
- **API & FHIR boundary:** `/api/v1/clinical/medications` · FHIR: `Medication, MedicationRequest, MedicationStatement`

## Clinical & Operational Safety Controls
Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/medication-prescribing.md) · [API & FHIR](../api/medication-prescribing.md) · [Filament](../filament/medication-prescribing.md) · [Livewire](../livewire/medication-prescribing.md) · [Inertia React](../react/medication-prescribing.md) · [Inertia Vue](../vue/medication-prescribing.md) · [Laravel Rust](../laravel-rust/medication-prescribing.md) · [Laravel Go](../laravel-go/medication-prescribing.md) · [Next.js](../nextjs/medication-prescribing.md) · [Nuxt](../nuxt/medication-prescribing.md) · [React Native](../react-native/medication-prescribing.md) · [Flutter & Dart](../flutter/medication-prescribing.md)
