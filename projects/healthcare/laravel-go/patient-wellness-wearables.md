# Liberu Health Laravel Go: Patient Wellness, Heart Rate & Wearable Telemetry

- **Go Module:** `github.com/liberusoftware/module-healthcare-patient-wellness-wearables-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Specs:** [Core](../core/patient-wellness-wearables.md) · [API](../api/patient-wellness-wearables.md) · [Inertia React](../react/patient-wellness-wearables.md)

## Go Implementation Specification
- Context-aware `pgx` copy/batch ingestion for wearable heart-rate series, exercise & post-exercise recovery sessions, adherence prompt scheduling workers, and Chi Inertia/API handlers.
- **Safety:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
