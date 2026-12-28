# Liberu Banking React Native + Expo: Real-Time FX & Multi-Currency Exchange

- **Host repository:** [`project-banking-mobile-react`](https://github.com/liberusoftware/project-banking-mobile-react)
- **Specs:** [Feature](../features/fx-currency-exchange.md) · [Core](../core/fx-currency-exchange.md) · [API](../api/fx-currency-exchange.md)

## React Native + Expo Mobile Specification
- **Screens & Navigation:** Expo Router screens consuming `/api/v1/banking/fx` with pull-to-refresh, cursor-paginated `FlatList`, and deep-link support.
- **Security & Biometrics:** Auth tokens stored in `expo-secure-store`; sensitive financial mutations require `expo-local-authentication` biometric SCA step-up and `Idempotency-Key`.
- **Reliability & Privacy:** Graceful offline/retry banners, `409`/`412` conflict refresh, native accessibility labels, and PII/PAN scrubbing from crash/analytics SDKs.
