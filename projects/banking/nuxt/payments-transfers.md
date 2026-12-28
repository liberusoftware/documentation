# Liberu Banking Nuxt 4 + Vue: Domestic, SEPA, SWIFT & P2P Payments

- **Host repository:** [`project-banking-nuxt-vue`](https://github.com/liberusoftware/project-banking-nuxt-vue)
- **Specs:** [Feature](../features/payments-transfers.md) · [Core](../core/payments-transfers.md) · [API](../api/payments-transfers.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/banking/payments` with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match` headers.
- **Composables & State:** Typed `useFetch`/`$fetch` composables with Pinia UI-only state; zero client-side ledger or FX fee calculations.
- **UX States:** Loading, empty, `422`, `403`, and `409`/`412` states with WCAG 2.2 AA accessibility and PII-free telemetry.
