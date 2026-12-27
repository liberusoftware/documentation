# Liberu Health Feature: Hospital ADT, Wards & Bed Management

- **Product family:** Liberu Hospital
- **Domain ownership:** Inpatient admissions, discharges, inter-ward transfers, ward capacity, bed allocation, and discharge planning.
- **Canonical entities:** `admissions, transfers, discharges, wards, beds, bed_allocations`
- **API & FHIR boundary:** `/api/v1/hospital/adt` · FHIR: `Encounter (inpatient), Location (ward/bed)`

## Clinical & Operational Safety Controls
Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.

## Layer Specifications
- [Core domain](../core/hospital-adt.md) · [API & FHIR](../api/hospital-adt.md) · [Filament](../filament/hospital-adt.md) · [Livewire](../livewire/hospital-adt.md) · [Inertia React](../react/hospital-adt.md) · [Inertia Vue](../vue/hospital-adt.md) · [Laravel Rust](../laravel-rust/hospital-adt.md) · [Laravel Go](../laravel-go/hospital-adt.md) · [Next.js](../nextjs/hospital-adt.md) · [Nuxt](../nuxt/hospital-adt.md) · [React Native](../react-native/hospital-adt.md) · [Flutter & Dart](../flutter/hospital-adt.md)
