# Liberu Health Nuxt 4 + Vue: Tenancy, Organisations & Locations

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/tenancy-organisations.md) · [Core](../core/tenancy-organisations.md) · [API](../api/tenancy-organisations.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/healthcare/organisations` (`Organization, Location, CareTeam`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
