# Liberu Health API: Patient Wellness, Heart Rate & Wearable Telemetry

- **Package identifier:** `module-healthcare-patient-wellness-wearables-api`
- **Route namespace:** `/api/v1/patient/wellness`
- **FHIR R4 / Exchange:** `Observation (heart-rate, exercise-session, vital-signs), Device, CarePlan`
- **Core domain:** [core/patient-wellness-wearables.md](../core/patient-wellness-wearables.md)

## HTTP & Interoperability Contract
- **Endpoints:** Batch wearable telemetry ingest (`POST /api/v1/patient/wellness/heart-rate/batch`), exercise & recovery sessions (`POST /api/v1/patient/wellness/exercise-sessions`), home vitals/results log (`POST /api/v1/patient/wellness/vitals`), adherence & refill prompts (`GET /api/v1/patient/wellness/medication-prompts`, `POST /api/v1/patient/wellness/adherence-logs`).
- **OpenAPI 3.1:** Explicit `snake_case` DTOs, RFC 9457 Problem Details, `Idempotency-Key` for offline mobile sync retries, and rate-limited ingestion.
- **Safety & Audit:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
