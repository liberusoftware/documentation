# Liberu Health React Native + Expo: Pharmacy Stock, Batches & Controlled Drugs

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/pharmacy-controlled-drugs.md) · [Core](../core/pharmacy-controlled-drugs.md) · [API](../api/pharmacy-controlled-drugs.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/pharmacy/inventory` (`MedicationKnowledge, SupplyDelivery`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.`
