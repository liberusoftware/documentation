# Liberu Health Feature: Medication Catalogue & Prescribing

- **Product family:** Liberu Clinical
- **Domain ownership:** dm+d medication catalogue, prescribing decisions, prescription requests, reconciliation, and interaction/allergy checks.
- **Canonical entities:** `medication_products, medication_requests, prescription_items, medication_statements, reconciliations`
- **API & FHIR boundary:** `/api/v1/clinical/medications` · FHIR: `Medication, MedicationRequest, MedicationStatement`

## Clinical & Operational Safety Controls
Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.

## Layer Specifications
- [Core domain](../core/medication-prescribing.md) · [API & FHIR](../api/medication-prescribing.md) · [Filament](../filament/medication-prescribing.md) · [Livewire](../livewire/medication-prescribing.md) · [Inertia React](../react/medication-prescribing.md) · [Inertia Vue](../vue/medication-prescribing.md) · [Laravel Rust](../laravel-rust/medication-prescribing.md) · [Laravel Go](../laravel-go/medication-prescribing.md) · [Next.js](../nextjs/medication-prescribing.md) · [Nuxt](../nuxt/medication-prescribing.md) · [React Native](../react-native/medication-prescribing.md) · [Flutter & Dart](../flutter/medication-prescribing.md)
