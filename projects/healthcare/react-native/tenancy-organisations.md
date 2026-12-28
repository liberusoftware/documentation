# Liberu Health React Native + Expo: Tenancy, Organisations & Locations

- **Host repository:** [`project-healthcare-mobile-react`](https://github.com/liberusoftware/project-healthcare-mobile-react)
- **Authoritative specs:** [Feature](../features/tenancy-organisations.md) · [Core](../core/tenancy-organisations.md) · [API](../api/tenancy-organisations.md)

## React Native + Expo Mobile Specification
- **Screens & API:** Expo Router screens consuming `/api/v1/healthcare/organisations` (`Organization, Location, CareTeam`) with cursor-paginated lists, `Idempotency-Key`, and `ETag`/`If-Match` concurrency handling.
- **Security & Biometrics:** Tokens stored in `expo-secure-store`; step-up biometric/MFA verification for sensitive clinical/patient actions; zero unencrypted PHI in offline caches or crash logs.
- **Accessibility & Safety:** Native accessibility roles/labels, loading/empty/`403`/`409`/`422` states, and `Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.`
