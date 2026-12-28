# Liberu Health Nuxt 4 + Vue: Clinical Documents & Attachments

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/clinical-documents.md) · [Core](../core/clinical-documents.md) · [API](../api/clinical-documents.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/healthcare/documents` (`DocumentReference, Binary`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.
