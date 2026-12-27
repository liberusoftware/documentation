# Liberu Health Feature: Terminology & Code Systems

- **Product family:** Shared Foundation
- **Domain ownership:** Versioned clinical terminologies (SNOMED CT, dm+d, ICD-10, OPCS-4, LOINC, UCUM), value sets, and concept mappings.
- **Canonical entities:** `code_systems, code_system_versions, concepts, value_sets, concept_maps`
- **API & FHIR boundary:** `/api/v1/healthcare/terminology` · FHIR: `CodeSystem, ValueSet, ConceptMap`

## Clinical & Operational Safety Controls
Pin terminology release versions per record; preserve original code, system version, and display text.

## Layer Specifications
- [Core domain](../core/terminology-services.md) · [API & FHIR](../api/terminology-services.md) · [Filament](../filament/terminology-services.md) · [Livewire](../livewire/terminology-services.md) · [Inertia React](../react/terminology-services.md) · [Inertia Vue](../vue/terminology-services.md) · [Laravel Rust](../laravel-rust/terminology-services.md) · [Laravel Go](../laravel-go/terminology-services.md) · [Next.js](../nextjs/terminology-services.md) · [Nuxt](../nuxt/terminology-services.md) · [React Native](../react-native/terminology-services.md) · [Flutter & Dart](../flutter/terminology-services.md)
