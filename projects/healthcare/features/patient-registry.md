# Liberu Health Feature: Patient Registry & Identity Matching

- **Product family:** Shared Foundation
- **Domain ownership:** Master patient index, demographics, NHS/national identifiers, contacts, representatives, and governed duplicate resolution.
- **Canonical entities:** `patients, patient_identifiers, patient_names, patient_addresses, representatives, identity_matches`
- **API & FHIR boundary:** `/api/v1/healthcare/patients` · FHIR: `Patient, RelatedPerson`

## Clinical & Operational Safety Controls
No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/patient-registry.md) · [API & FHIR](../api/patient-registry.md) · [Filament](../filament/patient-registry.md) · [Livewire](../livewire/patient-registry.md) · [Inertia React](../react/patient-registry.md) · [Inertia Vue](../vue/patient-registry.md) · [Laravel Rust](../laravel-rust/patient-registry.md) · [Laravel Go](../laravel-go/patient-registry.md) · [Next.js](../nextjs/patient-registry.md) · [Nuxt](../nuxt/patient-registry.md) · [React Native](../react-native/patient-registry.md) · [Flutter & Dart](../flutter/patient-registry.md)
