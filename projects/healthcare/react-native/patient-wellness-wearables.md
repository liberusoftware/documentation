# Liberu Health React Native + Expo: Patient Wellness, Heart Rate & Wearable Telemetry

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Specs:** [Feature](../features/patient-wellness-wearables.md) · [Core](../core/patient-wellness-wearables.md) · [API](../api/patient-wellness-wearables.md)

## Mobile & Wearable Integration
- **Apple HealthKit & Android Health Connect:** Explicit opt-in consent flow before reading daytime HR, workout sessions, and post-exercise recovery HR; background sync with encrypted local queue and `Idempotency-Key` batch upload.
- **Bluetooth BLE Heart Rate Monitors:** Optional standard GATT Heart Rate Service (`0x180D`) live exercise/cooldown capture.
- **Prescription & Refill Prompts:** Local scheduled notifications with **zero PHI in notification payloads** (generic prompt text opening authenticated app view).
- **Safety:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
