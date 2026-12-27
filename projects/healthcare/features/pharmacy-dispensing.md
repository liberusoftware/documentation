# Liberu Health Feature: Pharmacy Dispensing & Clinical Screening

- **Product family:** Liberu Pharmacy
- **Domain ownership:** Prescription intake, patient/prescriber verification, clinical/legal checks, dispensing, substitution, and counselling.
- **Canonical entities:** `dispense_orders, clinical_checks, dispenses, substitutions, counselling_records, claims`
- **API & FHIR boundary:** `/api/v1/pharmacy/dispensing` · FHIR: `MedicationDispense, Task`

## Clinical & Operational Safety Controls
Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.

## Layer Specifications
- [Core domain](../core/pharmacy-dispensing.md) · [API & FHIR](../api/pharmacy-dispensing.md) · [Filament](../filament/pharmacy-dispensing.md) · [Livewire](../livewire/pharmacy-dispensing.md) · [Inertia React](../react/pharmacy-dispensing.md) · [Inertia Vue](../vue/pharmacy-dispensing.md) · [Laravel Rust](../laravel-rust/pharmacy-dispensing.md) · [Laravel Go](../laravel-go/pharmacy-dispensing.md) · [Next.js](../nextjs/pharmacy-dispensing.md) · [Nuxt](../nuxt/pharmacy-dispensing.md) · [React Native](../react-native/pharmacy-dispensing.md) · [Flutter & Dart](../flutter/pharmacy-dispensing.md)
