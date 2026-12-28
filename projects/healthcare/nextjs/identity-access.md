# Liberu Health Next.js + React: Identity & Access Governance

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/identity-access.md) · [Core](../core/identity-access.md) · [API](../api/identity-access.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/healthcare/identity` (`N/A (OIDC/OAuth2 + SMART on FHIR scopes)`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Mandatory MFA for workforce; break-glass requires explicit reason, bounded duration, immediate alert, and retrospective CSO/IG review.
