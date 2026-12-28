# Liberu Banking React Native + Expo: Fraud Detection, AML & Regulatory Hooks

- **Host repository:** [`project-banking-mobile-react`](https://github.com/liberusoftware/project-banking-mobile-react)
- **Specs:** [Feature](../features/fraud-aml-compliance.md) · [Core](../core/fraud-aml-compliance.md) · [API](../api/fraud-aml-compliance.md)

## React Native + Expo Mobile Specification
- **Screens & Navigation:** Expo Router screens consuming `/api/v1/banking/compliance` with pull-to-refresh, cursor-paginated `FlatList`, and deep-link support.
- **Security & Biometrics:** Auth tokens stored in `expo-secure-store`; sensitive financial mutations require `expo-local-authentication` biometric SCA step-up and `Idempotency-Key`.
- **Reliability & Privacy:** Graceful offline/retry banners, `409`/`412` conflict refresh, native accessibility labels, and PII/PAN scrubbing from crash/analytics SDKs.
