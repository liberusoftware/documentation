# Liberu Health React Native + Expo: Liberu Health ERP (Finance, Workforce & Assets)

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/health-erp-operations.md) · [Core](../core/health-erp-operations.md) · [API](../api/health-erp-operations.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/health-erp` (`Claim, Coverage, Device, Account`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.`
