# Liberu Health Nuxt 4 + Vue: Observations, Vitals, Allergies & Procedures

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/observations-allergies.md) · [Core](../core/observations-allergies.md) · [API](../api/observations-allergies.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/clinical/observations` (`Observation, AllergyIntolerance, Procedure`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
