# Liberu Health Feature: Practitioner Registry & Registrations

- **Product family:** Shared Foundation
- **Domain ownership:** Clinician profiles, professional registrations (GMC, NMC, GPhC, HCPC), qualifications, specialties, and site affiliations.
- **Canonical entities:** `practitioners, practitioner_registrations, qualifications, practitioner_affiliations`
- **API & FHIR boundary:** `/api/v1/healthcare/practitioners` · FHIR: `Practitioner, PractitionerRole`

## Clinical & Operational Safety Controls
Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/practitioner-registry.md) · [API & FHIR](../api/practitioner-registry.md) · [Filament](../filament/practitioner-registry.md) · [Livewire](../livewire/practitioner-registry.md) · [Inertia React](../react/practitioner-registry.md) · [Inertia Vue](../vue/practitioner-registry.md) · [Laravel Rust](../laravel-rust/practitioner-registry.md) · [Laravel Go](../laravel-go/practitioner-registry.md) · [Next.js](../nextjs/practitioner-registry.md) · [Nuxt](../nuxt/practitioner-registry.md) · [React Native](../react-native/practitioner-registry.md) · [Flutter & Dart](../flutter/practitioner-registry.md)
