# Liberu Health Feature: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Product family:** Shared Foundation
- **Domain ownership:** External protocol adapters for FHIR R4/UK Core, HL7 v2 messaging, DICOM/PACS imaging references, and reconciliation.
- **Canonical entities:** `fhir_mappings, hl7_messages, hl7_acks, dicom_studies, integration_dead_letters`
- **API & FHIR boundary:** `/fhir/R4 & /api/v1/healthcare/interoperability` · FHIR: `Bundle, CapabilityStatement, ImagingStudy`

## Clinical & Operational Safety Controls
Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.

## Layer Specifications
- [Core domain](../core/interoperability-fhir.md) · [API & FHIR](../api/interoperability-fhir.md) · [Filament](../filament/interoperability-fhir.md) · [Livewire](../livewire/interoperability-fhir.md) · [Inertia React](../react/interoperability-fhir.md) · [Inertia Vue](../vue/interoperability-fhir.md) · [Laravel Rust](../laravel-rust/interoperability-fhir.md) · [Laravel Go](../laravel-go/interoperability-fhir.md) · [Next.js](../nextjs/interoperability-fhir.md) · [Nuxt](../nuxt/interoperability-fhir.md) · [React Native](../react-native/interoperability-fhir.md) · [Flutter & Dart](../flutter/interoperability-fhir.md)
