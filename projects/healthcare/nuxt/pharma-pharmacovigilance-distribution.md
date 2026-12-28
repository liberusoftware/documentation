# Liberu Health Nuxt 4 + Vue: Pharmacovigilance, Recalls & GDP Distribution

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/pharma-pharmacovigilance-distribution.md) · [Core](../core/pharma-pharmacovigilance-distribution.md) · [API](../api/pharma-pharmacovigilance-distribution.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/pharma/pharmacovigilance` (`AdverseEvent, SupplyDelivery`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.
