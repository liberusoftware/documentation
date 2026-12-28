# Liberu Health React Native + Expo: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/interoperability-fhir.md) · [Core](../core/interoperability-fhir.md) · [API](../api/interoperability-fhir.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/fhir/R4` (`Bundle, CapabilityStatement, ImagingStudy`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.`
