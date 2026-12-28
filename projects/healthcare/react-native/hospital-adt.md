# Liberu Health React Native + Expo: Hospital ADT, Wards & Bed Management

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/hospital-adt.md) · [Core](../core/hospital-adt.md) · [API](../api/hospital-adt.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/hospital/adt` (`Encounter (inpatient), Location (ward/bed)`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.`
