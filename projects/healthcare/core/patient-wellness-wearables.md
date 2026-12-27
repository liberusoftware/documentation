# Liberu Health Core: Patient Wellness, Heart Rate & Wearable Telemetry

- **Package identifier:** `module-healthcare-patient-wellness-wearables`
- **Product family:** Liberu Patient & General Health
- **Feature specification:** [features/patient-wellness-wearables.md](../features/patient-wellness-wearables.md)

## Domain & Persistence Contract
- **Owns:** Daily patient-logged wellness, resting/active/exercise/post-exercise recovery heart rate tracking, wearable/HealthKit/Health Connect ingestion, home vitals (BP, glucose, SpO2, weight), and medication adherence/refill prompts.
- **Tables / entities:** `wellness_logs, heart_rate_series, exercise_sessions, recovery_hr_measurements, wearable_connections, adherence_prompts, adherence_logs` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `patient_id` scoped, UTC + explicit clinical/device effective time, `provenance_source` enum: `patient_manual` | `wearable_healthkit` | `wearable_health_connect` | `wearable_ble`, `device_model`, `confidence_flag`).
- **Actions & Queries:** Idempotent batch ingestion for wearable HR time-series (`Idempotency-Key` + dedup by `(patient_id, device_id, recorded_at)`), exercise session + recovery HR calculation, adherence event logging, and clinician-viewable summary projections.
- **Safety & Audit:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
