# Liberu Health React Native + Expo: Pharma Product Master & Batch Genealogy

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/pharma-manufacturing-batch.md) · [Core](../core/pharma-manufacturing-batch.md) · [API](../api/pharma-manufacturing-batch.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/pharma/manufacturing` (`MedicinalProductDefinition, Ingredient`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Full forward/backward lot traceability; equipment calibration/status checks before batch execution.`
