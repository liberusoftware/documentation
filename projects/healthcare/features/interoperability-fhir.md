# Liberu Health Feature: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Product family:** Shared Foundation
- **Domain ownership:** External protocol adapters for FHIR R4/UK Core, HL7 v2 messaging, DICOM/PACS imaging references, and reconciliation.
- **Canonical entities:** `fhir_mappings, hl7_messages, hl7_acks, dicom_studies, integration_dead_letters`
- **API & FHIR boundary:** `/fhir/R4 & /api/v1/healthcare/interoperability` · FHIR: `Bundle, CapabilityStatement, ImagingStudy`

## Clinical & Operational Safety Controls
Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/interoperability-fhir.md) · [API & FHIR](../api/interoperability-fhir.md) · [Filament](../filament/interoperability-fhir.md) · [Livewire](../livewire/interoperability-fhir.md) · [Inertia React](../react/interoperability-fhir.md) · [Inertia Vue](../vue/interoperability-fhir.md) · [Laravel Rust](../laravel-rust/interoperability-fhir.md) · [Laravel Go](../laravel-go/interoperability-fhir.md) · [Next.js](../nextjs/interoperability-fhir.md) · [Nuxt](../nuxt/interoperability-fhir.md) · [React Native](../react-native/interoperability-fhir.md) · [Flutter & Dart](../flutter/interoperability-fhir.md)
