# Liberu Health Next.js + React: Laboratory Analytics, QC & Result Escalation

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/laboratory-analytics-results.md) · [Core](../core/laboratory-analytics-results.md) · [API](../api/laboratory-analytics-results.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/laboratory/results` (`DiagnosticReport, Observation`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
