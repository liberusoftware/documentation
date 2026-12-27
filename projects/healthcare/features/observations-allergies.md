# Liberu Health Feature: Observations, Vitals, Allergies & Procedures

- **Product family:** Liberu Clinical
- **Domain ownership:** Vital signs, clinical observations with UCUM units, allergies/adverse reactions, intolerances, and clinical procedures.
- **Canonical entities:** `observations, vital_sign_sets, allergies, adverse_reactions, procedures`
- **API & FHIR boundary:** `/api/v1/clinical/observations` · FHIR: `Observation, AllergyIntolerance, Procedure`

## Clinical & Operational Safety Controls
Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.

## Layer Specifications
- [Core domain](../core/observations-allergies.md) · [API & FHIR](../api/observations-allergies.md) · [Filament](../filament/observations-allergies.md) · [Livewire](../livewire/observations-allergies.md) · [Inertia React](../react/observations-allergies.md) · [Inertia Vue](../vue/observations-allergies.md) · [Laravel Rust](../laravel-rust/observations-allergies.md) · [Laravel Go](../laravel-go/observations-allergies.md) · [Next.js](../nextjs/observations-allergies.md) · [Nuxt](../nuxt/observations-allergies.md) · [React Native](../react-native/observations-allergies.md) · [Flutter & Dart](../flutter/observations-allergies.md)
