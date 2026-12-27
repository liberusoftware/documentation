# Liberu Health Feature: Nursing Observations & eMAR

- **Product family:** Liberu Hospital
- **Domain ownership:** Inpatient nursing observations (NEWS2), care rounding, and electronic Medication Administration Record (eMAR).
- **Canonical entities:** `nursing_observations, early_warning_scores, medication_administrations, mar_schedules`
- **API & FHIR boundary:** `/api/v1/hospital/nursing` · FHIR: `Observation, MedicationAdministration`

## Clinical & Operational Safety Controls
Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.

## Layer Specifications
- [Core domain](../core/hospital-nursing-mar.md) · [API & FHIR](../api/hospital-nursing-mar.md) · [Filament](../filament/hospital-nursing-mar.md) · [Livewire](../livewire/hospital-nursing-mar.md) · [Inertia React](../react/hospital-nursing-mar.md) · [Inertia Vue](../vue/hospital-nursing-mar.md) · [Laravel Rust](../laravel-rust/hospital-nursing-mar.md) · [Laravel Go](../laravel-go/hospital-nursing-mar.md) · [Next.js](../nextjs/hospital-nursing-mar.md) · [Nuxt](../nuxt/hospital-nursing-mar.md) · [React Native](../react-native/hospital-nursing-mar.md) · [Flutter & Dart](../flutter/hospital-nursing-mar.md)
