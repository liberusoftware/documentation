# Liberu Health Next.js + React: Pharma QMS, Deviations, CAPA & Submissions

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/pharma-quality-regulatory.md) · [Core](../core/pharma-quality-regulatory.md) · [API](../api/pharma-quality-regulatory.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/pharma/quality` (`RegulatedAuthorization, Task`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
