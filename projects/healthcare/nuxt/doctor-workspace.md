# Liberu Health Nuxt 4 + Vue: Liberu Doctor Clinician Workspace

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/doctor-workspace.md) · [Core](../core/doctor-workspace.md) · [API](../api/doctor-workspace.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/doctor-workspace` (`Task, Communication, DiagnosticReport`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
