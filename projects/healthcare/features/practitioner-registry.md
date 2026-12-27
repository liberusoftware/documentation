# Liberu Health Feature: Practitioner Registry & Registrations

- **Product family:** Shared Foundation
- **Domain ownership:** Clinician profiles, professional registrations (GMC, NMC, GPhC, HCPC), qualifications, specialties, and site affiliations.
- **Canonical entities:** `practitioners, practitioner_registrations, qualifications, practitioner_affiliations`
- **API & FHIR boundary:** `/api/v1/healthcare/practitioners` · FHIR: `Practitioner, PractitionerRole`

## Clinical & Operational Safety Controls
Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.

## Layer Specifications
- [Core domain](../core/practitioner-registry.md) · [API & FHIR](../api/practitioner-registry.md) · [Filament](../filament/practitioner-registry.md) · [Livewire](../livewire/practitioner-registry.md) · [Inertia React](../react/practitioner-registry.md) · [Inertia Vue](../vue/practitioner-registry.md) · [Laravel Rust](../laravel-rust/practitioner-registry.md) · [Laravel Go](../laravel-go/practitioner-registry.md) · [Next.js](../nextjs/practitioner-registry.md) · [Nuxt](../nuxt/practitioner-registry.md) · [React Native](../react-native/practitioner-registry.md) · [Flutter & Dart](../flutter/practitioner-registry.md)
