# Liberu Health React Native + Expo: Liberu Patient Portal & Self-Service

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/patient-portal.md) · [Core](../core/patient-portal.md) · [API](../api/patient-portal.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/patient-portal` (`Patient, Appointment, DocumentReference, Consent`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Strong identity proofing; respect record-release embargoes and proxy/representation boundaries; no domain logic in client.`
