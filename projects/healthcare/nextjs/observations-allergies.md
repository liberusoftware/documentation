# Liberu Health Next.js + React: Observations, Vitals, Allergies & Procedures

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/observations-allergies.md) · [Core](../core/observations-allergies.md) · [API](../api/observations-allergies.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/clinical/observations` (`Observation, AllergyIntolerance, Procedure`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
