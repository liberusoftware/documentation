# Liberu Health Flutter & Dart Mobile/Desktop: Patient Wellness, Heart Rate & Wearable Telemetry

- **Host repository:** [`project-healthcare-mobile-flutter`](https://github.com/liberusoftware/project-healthcare-mobile-flutter)
- **Specs:** [Feature](../features/patient-wellness-wearables.md) · [Core](../core/patient-wellness-wearables.md) · [API](../api/patient-wellness-wearables.md)

## Mobile & Wearable Integration
- **HealthKit / Health Connect Platform Channels:** Reviewed native channel interfaces for daytime HR, exercise sessions, and post-exercise recovery HR; encrypted offline cache and idempotent sync.
- **Prescription & Refill Prompts:** Privacy-preserving local notifications (no drug names/PHI on lock screen), adherence logging, and home vitals/results entry.
- **Safety:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
