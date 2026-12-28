# Liberu Health React Native + Expo: Practitioner Registry & Registrations

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/practitioner-registry.md) · [Core](../core/practitioner-registry.md) · [API](../api/practitioner-registry.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/healthcare/practitioners` (`Practitioner, PractitionerRole`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.`
