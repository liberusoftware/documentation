# Liberu Health React Native + Expo: Patient Wellness, Heart Rate & Wearable Telemetry

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/patient-wellness-wearables.md) · [Core](../core/patient-wellness-wearables.md) · [API](../api/patient-wellness-wearables.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/patient/wellness` (`Observation (heart-rate, exercise-session, vital-signs), Device, CarePlan`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.`
