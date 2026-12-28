# Liberu Health Feature: Patient Wellness, Heart Rate & Wearable Telemetry

- **Product family:** Liberu Patient & General Health
- **Domain ownership:** Daily patient-logged wellness, resting/active/exercise/post-exercise recovery heart rate tracking, wearable/HealthKit/Health Connect ingestion, home vitals (BP, glucose, SpO2, weight), and medication adherence/refill prompts.
- **Canonical entities:** `wellness_logs, heart_rate_series, exercise_sessions, recovery_hr_measurements, wearable_connections, adherence_prompts, adherence_logs`
- **API & FHIR boundary:** `/api/v1/patient/wellness` · FHIR: `Observation (heart-rate, exercise-session, vital-signs), Device, CarePlan`

## Clinical & Operational Safety Controls
Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/patient-wellness-wearables.md) · [API & FHIR](../api/patient-wellness-wearables.md) · [Filament](../filament/patient-wellness-wearables.md) · [Livewire](../livewire/patient-wellness-wearables.md) · [Inertia React](../react/patient-wellness-wearables.md) · [Inertia Vue](../vue/patient-wellness-wearables.md) · [Laravel Rust](../laravel-rust/patient-wellness-wearables.md) · [Laravel Go](../laravel-go/patient-wellness-wearables.md) · [Next.js](../nextjs/patient-wellness-wearables.md) · [Nuxt](../nuxt/patient-wellness-wearables.md) · [React Native](../react-native/patient-wellness-wearables.md) · [Flutter & Dart](../flutter/patient-wellness-wearables.md)
