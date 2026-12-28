# Liberu Health Nuxt 4 + Vue: Pharmacy Dispensing & Clinical Screening

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/pharmacy-dispensing.md) · [Core](../core/pharmacy-dispensing.md) · [API](../api/pharmacy-dispensing.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/pharmacy/dispensing` (`MedicationDispense, Task`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
