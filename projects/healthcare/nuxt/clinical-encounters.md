# Liberu Health Nuxt 4 + Vue: Encounters, Notes, Diagnoses & Referrals

- **Host repository:** [`project-healthcare-nuxt-vue`](https://github.com/liberusoftware/project-healthcare-nuxt-vue)
- **Authoritative specs:** [Feature](../features/clinical-encounters.md) · [Core](../core/clinical-encounters.md) · [API](../api/clinical-encounters.md)

## Nuxt 4 SSR & BFF Specification
- **Pages & Server Routes:** Nuxt 4 `server/api/` BFF routes proxy `/api/v1/clinical/encounters` (`Encounter, Condition, CarePlan, ServiceRequest`) with `HttpOnly` session cookies and forward `Idempotency-Key` / `If-Match`.
- **Composables & State:** Typed `useFetch`/`$fetch` composables; zero client-side clinical rule evaluation or PHI in URLs/analytics/storage.
- **UX States:** Loading, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA compliance.
- **Safety:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
