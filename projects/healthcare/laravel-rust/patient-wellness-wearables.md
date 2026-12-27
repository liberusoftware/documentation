# Liberu Health Laravel Rust: Patient Wellness, Heart Rate & Wearable Telemetry

- **Crate:** `module-healthcare-patient-wellness-wearables-laravel-rust` (`liberu-healthcare-patient-wellness-wearables`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Specs:** [Core](../core/patient-wellness-wearables.md) · [API](../api/patient-wellness-wearables.md) · [Inertia React](../react/patient-wellness-wearables.md)

## Rust Implementation Specification
- High-throughput SQLx batch ingestion for wearable heart-rate series and exercise recovery sessions, strict `patient_id`/`tenant_id` policy checks, and Axum Inertia/API handlers.
- **Safety:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
