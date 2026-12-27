# Liberu Health Livewire: Patient Wellness, Heart Rate & Wearable Telemetry

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Specs:** [Feature](../features/patient-wellness-wearables.md) · [Core](../core/patient-wellness-wearables.md) · [API](../api/patient-wellness-wearables.md)

## Presentation & Boundary Contract
- **Clinician & Patient Views:** Visualize daytime heart rate trends, exercise & post-exercise recovery curves, patient-logged home vitals, and medication adherence alongside clinician-verified observations (with clear provenance badges).
- **Safety:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
