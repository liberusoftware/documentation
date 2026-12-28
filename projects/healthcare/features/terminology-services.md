# Liberu Health Feature: Terminology & Code Systems

- **Product family:** Shared Foundation
- **Domain ownership:** Versioned clinical terminologies (SNOMED CT, dm+d, ICD-10, OPCS-4, LOINC, UCUM), value sets, and concept mappings.
- **Canonical entities:** `code_systems, code_system_versions, concepts, value_sets, concept_maps`
- **API & FHIR boundary:** `/api/v1/healthcare/terminology` · FHIR: `CodeSystem, ValueSet, ConceptMap`

## Clinical & Operational Safety Controls
Pin terminology release versions per record; preserve original code, system version, and display text.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/terminology-services.md) · [API & FHIR](../api/terminology-services.md) · [Filament](../filament/terminology-services.md) · [Livewire](../livewire/terminology-services.md) · [Inertia React](../react/terminology-services.md) · [Inertia Vue](../vue/terminology-services.md) · [Laravel Rust](../laravel-rust/terminology-services.md) · [Laravel Go](../laravel-go/terminology-services.md) · [Next.js](../nextjs/terminology-services.md) · [Nuxt](../nuxt/terminology-services.md) · [React Native](../react-native/terminology-services.md) · [Flutter & Dart](../flutter/terminology-services.md)
