# Liberu Health React Native + Expo: Liberu Doctor Clinician Workspace

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/doctor-workspace.md) · [Core](../core/doctor-workspace.md) · [API](../api/doctor-workspace.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/doctor-workspace` (`Task, Communication, DiagnosticReport`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Persistent active-patient context guard; track acknowledgement of abnormal/critical results.`
