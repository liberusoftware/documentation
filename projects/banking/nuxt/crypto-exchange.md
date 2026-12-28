# Liberu Banking Nuxt 4 + Vue: Crypto Wallet, Spot Exchange & Staking

- **Host repository:** [`project-banking-nuxt-vue`](https://github.com/liberusoftware/project-banking-nuxt-vue)
- **Specs:** [Feature](../features/crypto-exchange.md) · [Core](../core/crypto-exchange.md) · [API](../api/crypto-exchange.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/banking/crypto` with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match` headers.
- **Composables & State:** Typed `useFetch`/`$fetch` composables with Pinia UI-only state; zero client-side ledger or FX fee calculations.
- **UX States:** Loading, empty, `422`, `403`, and `409`/`412` states with WCAG 2.2 AA accessibility and PII-free telemetry.
