# Liberu Health Feature: Patient Wellness, Heart Rate & Wearable Telemetry

- **Product family:** Liberu Patient & General Health
- **Domain ownership:** Daily patient-logged wellness, resting/active/exercise/post-exercise recovery heart rate tracking, wearable/HealthKit/Health Connect ingestion, home vitals (BP, glucose, SpO2, weight), and medication adherence/refill prompts.
- **Canonical entities:** `wellness_logs, heart_rate_series, exercise_sessions, recovery_hr_measurements, wearable_connections, adherence_prompts, adherence_logs`
- **API & FHIR boundary:** `/api/v1/patient/wellness` · FHIR: `Observation (heart-rate, exercise-session, vital-signs), Device, CarePlan`

## Detailed Capabilities
1. **Heart Rate Tracking (Daytime, Exercise & Post-Exercise Recovery):**
   - Continuous/sampled daytime resting & active heart rate (`bpm`, timestamp, activity state, device source).
   - Exercise session tracking (activity type, start/end, duration, HR zones, peak HR, average HR).
   - Post-exercise recovery heart rate (`1-min`, `2-min`, `5-min` post-cooldown delta) with trend history.
2. **General Health & Results Logging:**
   - Patient-logged home blood pressure, blood glucose, SpO2, weight, temperature, peak flow, and symptom/PROMS diaries.
   - Plain-language display of clinician-released lab/diagnostic results alongside reference ranges and clinician notes.
3. **Prescription & Adherence Prompting:**
   - Configurable dose-time reminders, repeat-prescription/refill lead-time prompts, missed-dose escalation guidance, and adherence logs.
   - Prompts surface pharmacist/clinician instructions verbatim and never autonomously modify prescriptions.

## Clinical & Operational Safety Controls
Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.

## Layer Specifications
- [Core domain](../core/patient-wellness-wearables.md) · [API & FHIR](../api/patient-wellness-wearables.md) · [Filament](../filament/patient-wellness-wearables.md) · [Livewire](../livewire/patient-wellness-wearables.md) · [Inertia React](../react/patient-wellness-wearables.md) · [Inertia Vue](../vue/patient-wellness-wearables.md) · [Laravel Rust](../laravel-rust/patient-wellness-wearables.md) · [Laravel Go](../laravel-go/patient-wellness-wearables.md) · [Next.js](../nextjs/patient-wellness-wearables.md) · [Nuxt](../nuxt/patient-wellness-wearables.md) · [React Native](../react-native/patient-wellness-wearables.md) · [Flutter & Dart](../flutter/patient-wellness-wearables.md)
