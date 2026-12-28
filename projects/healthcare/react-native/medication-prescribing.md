# Liberu Health React Native + Expo: Medication Catalogue & Prescribing

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/medication-prescribing.md) · [Core](../core/medication-prescribing.md) · [API](../api/medication-prescribing.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/clinical/medications` (`Medication, MedicationRequest, MedicationStatement`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.`
