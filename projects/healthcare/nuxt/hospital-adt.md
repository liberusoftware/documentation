# Liberu Health Nuxt 4 + Vue: Hospital ADT, Wards & Bed Management

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/hospital-adt.md) · [Core](../core/hospital-adt.md) · [API](../api/hospital-adt.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/hospital/adt` (`Encounter (inpatient), Location (ward/bed)`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
