# Liberu Health React Native + Expo: Pharmacy Dispensing & Clinical Screening

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/pharmacy-dispensing.md) · [Core](../core/pharmacy-dispensing.md) · [API](../api/pharmacy-dispensing.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/pharmacy/dispensing` (`MedicationDispense, Task`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.`
