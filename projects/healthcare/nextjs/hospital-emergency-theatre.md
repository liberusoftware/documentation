# Liberu Health Next.js + React: Emergency Department & Theatre Workflows

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/hospital-emergency-theatre.md) · [Core](../core/hospital-emergency-theatre.md) · [API](../api/hospital-emergency-theatre.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/hospital/acute` (`Encounter, Procedure, Task`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
