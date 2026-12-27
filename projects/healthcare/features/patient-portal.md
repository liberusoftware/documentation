# Liberu Health Feature: Liberu Patient Portal & Self-Service

- **Product family:** Liberu Patient
- **Domain ownership:** Patient-facing record summaries, appointment booking/viewing, secure messaging, consent management, and proxy access.
- **Canonical entities:** `portal_accounts, proxy_relationships, patient_messages, release_policies`
- **API & FHIR boundary:** `/api/v1/patient-portal` · FHIR: `Patient, Appointment, DocumentReference, Consent`

## Clinical & Operational Safety Controls
Strong identity proofing; respect record-release embargoes and proxy/representation boundaries; no domain logic in client.

## Layer Specifications
- [Core domain](../core/patient-portal.md) · [API & FHIR](../api/patient-portal.md) · [Filament](../filament/patient-portal.md) · [Livewire](../livewire/patient-portal.md) · [Inertia React](../react/patient-portal.md) · [Inertia Vue](../vue/patient-portal.md) · [Laravel Rust](../laravel-rust/patient-portal.md) · [Laravel Go](../laravel-go/patient-portal.md) · [Next.js](../nextjs/patient-portal.md) · [Nuxt](../nuxt/patient-portal.md) · [React Native](../react-native/patient-portal.md) · [Flutter & Dart](../flutter/patient-portal.md)
