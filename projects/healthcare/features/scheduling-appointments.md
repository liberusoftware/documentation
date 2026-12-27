# Liberu Health Feature: Scheduling & Appointments

- **Product family:** Liberu Clinical
- **Domain ownership:** Clinician schedules, bookable slots, outpatient appointments, check-in, attendance tracking, and follow-up recall.
- **Canonical entities:** `schedules, slots, appointments, appointment_participants, attendance_events`
- **API & FHIR boundary:** `/api/v1/clinical/appointments` · FHIR: `Schedule, Slot, Appointment`

## Clinical & Operational Safety Controls
Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.

## Layer Specifications
- [Core domain](../core/scheduling-appointments.md) · [API & FHIR](../api/scheduling-appointments.md) · [Filament](../filament/scheduling-appointments.md) · [Livewire](../livewire/scheduling-appointments.md) · [Inertia React](../react/scheduling-appointments.md) · [Inertia Vue](../vue/scheduling-appointments.md) · [Laravel Rust](../laravel-rust/scheduling-appointments.md) · [Laravel Go](../laravel-go/scheduling-appointments.md) · [Next.js](../nextjs/scheduling-appointments.md) · [Nuxt](../nuxt/scheduling-appointments.md) · [React Native](../react-native/scheduling-appointments.md) · [Flutter & Dart](../flutter/scheduling-appointments.md)
