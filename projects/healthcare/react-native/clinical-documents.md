# Liberu Health React Native + Expo: Clinical Documents & Attachments

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/clinical-documents.md) · [Core](../core/clinical-documents.md) · [API](../api/clinical-documents.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/healthcare/documents` (`DocumentReference, Binary`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.`
