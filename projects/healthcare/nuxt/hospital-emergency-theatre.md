# Liberu Health Nuxt 4 + Vue: Emergency Department & Theatre Workflows

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/hospital-emergency-theatre.md) · [Core](../core/hospital-emergency-theatre.md) · [API](../api/hospital-emergency-theatre.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/hospital/acute` (`Encounter, Procedure, Task`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
