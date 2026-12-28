# Liberu Health React Native + Expo: Laboratory Analytics, QC & Result Escalation

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/laboratory-analytics-results.md) · [Core](../core/laboratory-analytics-results.md) · [API](../api/laboratory-analytics-results.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/laboratory/results` (`DiagnosticReport, Observation`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.`
