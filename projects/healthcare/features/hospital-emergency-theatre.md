# Liberu Health Feature: Emergency Department & Theatre Workflows

- **Product family:** Liberu Hospital
- **Domain ownership:** ED triage/acuity tracking, resus/cubicle board, operating theatre scheduling, and perioperative checklists.
- **Canonical entities:** `ed_attendances, triage_assessments, theatre_sessions, surgical_cases, perioperative_checklists`
- **API & FHIR boundary:** `/api/v1/hospital/acute` · FHIR: `Encounter, Procedure, Task`

## Clinical & Operational Safety Controls
High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.

## Layer Specifications
- [Core domain](../core/hospital-emergency-theatre.md) · [API & FHIR](../api/hospital-emergency-theatre.md) · [Filament](../filament/hospital-emergency-theatre.md) · [Livewire](../livewire/hospital-emergency-theatre.md) · [Inertia React](../react/hospital-emergency-theatre.md) · [Inertia Vue](../vue/hospital-emergency-theatre.md) · [Laravel Rust](../laravel-rust/hospital-emergency-theatre.md) · [Laravel Go](../laravel-go/hospital-emergency-theatre.md) · [Next.js](../nextjs/hospital-emergency-theatre.md) · [Nuxt](../nuxt/hospital-emergency-theatre.md) · [React Native](../react-native/hospital-emergency-theatre.md) · [Flutter & Dart](../flutter/hospital-emergency-theatre.md)
