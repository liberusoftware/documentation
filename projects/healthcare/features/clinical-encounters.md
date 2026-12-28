# Liberu Health Feature: Encounters, Notes, Diagnoses & Referrals

- **Product family:** Liberu Clinical
- **Domain ownership:** Outpatient encounter lifecycle, signed consultation notes, problem lists, diagnoses, care plans, and referrals.
- **Canonical entities:** `encounters, clinical_notes, note_versions, diagnoses, care_plans, referrals`
- **API & FHIR boundary:** `/api/v1/clinical/encounters` · FHIR: `Encounter, Condition, CarePlan, ServiceRequest`

## Clinical & Operational Safety Controls
Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/clinical-encounters.md) · [API & FHIR](../api/clinical-encounters.md) · [Filament](../filament/clinical-encounters.md) · [Livewire](../livewire/clinical-encounters.md) · [Inertia React](../react/clinical-encounters.md) · [Inertia Vue](../vue/clinical-encounters.md) · [Laravel Rust](../laravel-rust/clinical-encounters.md) · [Laravel Go](../laravel-go/clinical-encounters.md) · [Next.js](../nextjs/clinical-encounters.md) · [Nuxt](../nuxt/clinical-encounters.md) · [React Native](../react-native/clinical-encounters.md) · [Flutter & Dart](../flutter/clinical-encounters.md)
