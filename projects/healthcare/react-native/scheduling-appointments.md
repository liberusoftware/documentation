# Liberu Health React Native + Expo: Scheduling & Appointments

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/scheduling-appointments.md) · [Core](../core/scheduling-appointments.md) · [API](../api/scheduling-appointments.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/clinical/appointments` (`Schedule, Slot, Appointment`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.`
