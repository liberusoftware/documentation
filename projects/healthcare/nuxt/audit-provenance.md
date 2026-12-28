# Liberu Health Nuxt 4 + Vue: Audit, Provenance & Record Signing

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/audit-provenance.md) · [Core](../core/audit-provenance.md) · [API](../api/audit-provenance.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/healthcare/audit` (`Provenance, AuditEvent`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
